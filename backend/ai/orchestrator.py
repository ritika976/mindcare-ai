import logging
from typing import Dict, Any, List, Optional, TypedDict
from langgraph.graph import StateGraph, END

from backend.safety.screen import safety_screen
from backend.agents.crisis_safety_agent import crisis_safety_agent
from backend.agents.emotion_agent import emotion_agent
from backend.agents.empathy_agent import empathy_agent
from backend.agents.wellness_agent import wellness_agent
from backend.agents.memory_agent import memory_agent

logger = logging.getLogger("mindcare.ai.orchestrator")


class AgentState(TypedDict):
    session_uuid: str
    username: str
    user_message: str
    is_crisis: bool
    safety_severity: str
    triggered_rules: List[str]
    language_detected: Optional[str]
    ml_risk_signal: Optional[str]
    detected_emotion: Optional[str]
    emotion_confidence: Optional[float]
    user_memories: List[str]
    reply: str
    crisis_resources: Optional[Dict[str, Any]]
    suggested_exercises: List[str]


class AgenticOrchestrator:
    """
    LangGraph StateGraph Multi-Agent Orchestrator.
    Enforces non-overridable safety routing:
      1. safety_screen_node executes FIRST on every message.
      2. Conditional edge immediately diverts crisis signals to crisis_safety_node,
         bypassing normal chat generation completely.
      3. Non-crisis messages flow through emotion -> memory -> empathy -> wellness.
    """

    def __init__(self):
        self.graph = self._build_graph()

    def _safety_screen_node(self, state: AgentState) -> Dict[str, Any]:
        safety_eval = safety_screen.evaluate(state["user_message"])
        return {
            "is_crisis": bool(safety_eval.is_crisis or safety_eval.recommended_action == "escalate_crisis"),
            "safety_severity": safety_eval.severity,
            "triggered_rules": safety_eval.triggered_rules,
            "language_detected": safety_eval.language_detected,
            "ml_risk_signal": safety_eval.ml_risk_signal,
        }

    def _route_after_safety(self, state: AgentState) -> str:
        if state["is_crisis"]:
            return "crisis_safety"
        return "emotion_analysis"

    def _crisis_safety_node(self, state: AgentState) -> Dict[str, Any]:
        logger.warning("Session '%s' diverted immediately to Crisis Safety Agent.", state["session_uuid"])
        crisis_out = crisis_safety_agent.process(
            user_message=state["user_message"],
            session_id=state["session_uuid"],
            severity=state["safety_severity"],
            triggered_rules=state["triggered_rules"],
        )
        return {
            "reply": crisis_out["reply"],
            "crisis_resources": crisis_out["crisis_resources"],
            "detected_emotion": "crisis_distress",
            "emotion_confidence": 1.0,
            "suggested_exercises": crisis_out["suggested_exercises"],
        }

    def _emotion_analysis_node(self, state: AgentState) -> Dict[str, Any]:
        emotion_out = emotion_agent.process(state["user_message"])
        return {
            "detected_emotion": emotion_out["predicted_emotion"],
            "emotion_confidence": emotion_out["confidence"],
        }

    def _memory_retrieval_node(self, state: AgentState) -> Dict[str, Any]:
        memories = memory_agent.get_user_memories(state["username"], query_text=state["user_message"])
        return {"user_memories": memories}

    def _empathy_node(self, state: AgentState) -> Dict[str, Any]:
        empathy_out = empathy_agent.process(
            user_message=state["user_message"],
            detected_emotion=state.get("detected_emotion") or "calm",
            user_memories=state.get("user_memories", []),
        )
        return {"reply": empathy_out["reply"]}

    def _wellness_node(self, state: AgentState) -> Dict[str, Any]:
        wellness_out = wellness_agent.process(
            emotion=state.get("detected_emotion") or "calm",
            user_input=state["user_message"],
        )
        return {
            "suggested_exercises": wellness_out["recommended_exercises"],
            "crisis_resources": None,
        }

    def _build_graph(self):
        workflow = StateGraph(AgentState)
        workflow.add_node("safety_screen", self._safety_screen_node)
        workflow.add_node("crisis_safety", self._crisis_safety_node)
        workflow.add_node("emotion_analysis", self._emotion_analysis_node)
        workflow.add_node("memory_retrieval", self._memory_retrieval_node)
        workflow.add_node("empathy", self._empathy_node)
        workflow.add_node("wellness", self._wellness_node)

        workflow.set_entry_point("safety_screen")
        workflow.add_conditional_edges(
            "safety_screen",
            self._route_after_safety,
            {
                "crisis_safety": "crisis_safety",
                "emotion_analysis": "emotion_analysis",
            },
        )
        workflow.add_edge("crisis_safety", END)
        workflow.add_edge("emotion_analysis", "memory_retrieval")
        workflow.add_edge("memory_retrieval", "empathy")
        workflow.add_edge("empathy", "wellness")
        workflow.add_edge("wellness", END)

        return workflow.compile()

    def process_message(self, session_uuid: str, user_message: str, username: str = "guest") -> Dict[str, Any]:
        initial_state: AgentState = {
            "session_uuid": session_uuid,
            "username": username,
            "user_message": user_message,
            "is_crisis": False,
            "safety_severity": "none",
            "triggered_rules": [],
            "language_detected": None,
            "ml_risk_signal": None,
            "detected_emotion": None,
            "emotion_confidence": None,
            "user_memories": [],
            "reply": "",
            "crisis_resources": None,
            "suggested_exercises": [],
        }
        final_state = self.graph.invoke(initial_state)

        return {
            "session_uuid": session_uuid,
            "reply": final_state["reply"],
            "is_crisis": final_state["is_crisis"],
            "crisis_resources": final_state.get("crisis_resources"),
            "detected_emotion": final_state.get("detected_emotion"),
            "emotion_confidence": final_state.get("emotion_confidence"),
            "suggested_exercises": final_state.get("suggested_exercises", []),
            "safety_metadata": {
                "severity": final_state.get("safety_severity"),
                "language_detected": final_state.get("language_detected"),
                "triggered_rules": final_state.get("triggered_rules", []),
                "ml_risk_signal": final_state.get("ml_risk_signal"),
            },
        }


orchestrator = AgenticOrchestrator()
