from state import GraphState
from memory.semantic import SemanticMemory
from memory.episodic import EpisodicMemory
from memory.working import WorkingMemory
from memory.decay import compute_decay_score, effective_confidence
from memory.conflict import detect_conflict, resolve_conflict

# concrete stores (still thin adapters)
semantic_store = SemanticMemory()
episodic_store = EpisodicMemory()
working_store = WorkingMemory()


def fetch_memories(state: GraphState) -> GraphState:
    user_id = state["user_id"]
    session_id = state["session_id"]

    # ---- Semantic ----
    semantic = semantic_store.read(user_id=user_id, key=None) or []
    state["retrieved_semantic_memories"] = semantic

    # ---- Episodic (query embedding mocked for now) ----
    episodic = episodic_store.read(
        user_id=user_id,
        query_embedding=None,
        min_confidence=0.2
    ) or []
    state["retrieved_episodic_memories"] = episodic

    # ---- Working ----
    wm = working_store.get(user_id=user_id, session_id=session_id)
    state["retrieved_working_memories"] = wm or []

    return state


def stage_memory_writes(state: GraphState) -> GraphState:
    """
    Translate reasoning artifacts into proposed writes.
    """
    proposals = []

    # example heuristic: explicit self-identification
    text = state["user_input"].lower()
    if "my name is" in text:
        name = state["user_input"].split("is")[-1].strip()
        proposals.append({
            "content": {"key": "user_name", "value": name},
            "tier": "semantic",
            "confidence": 0.9,
            "source": "explicit_user_statement",
            "decay_policy": "low",
            "overwrite_policy": "high_confidence_only"
        })

    state["proposed_memory_writes"] = proposals
    return state


def commit_memory_writes(state: GraphState) -> GraphState:
    user_id = state["user_id"]

    for write in state["proposed_memory_writes"]:
        if write["tier"] == "semantic":
            key = write["content"]["key"]
            value = write["content"]["value"]

            existing = semantic_store.read(user_id=user_id, key=key)
            if existing:
                old = existing[0]
                if detect_conflict(old["value"], value):
                    decision = resolve_conflict(
                        old_confidence=old["confidence"],
                        new_confidence=write["confidence"]
                    )
                    if decision == "require_human_review":
                        state["requires_human_review"] = True
                        continue
                    if decision == "keep_old":
                        continue

            semantic_store.write({
                "user_id": user_id,
                "key": key,
                "value": value,
                "confidence": write["confidence"],
                "source": write["source"]
            })

        elif write["tier"] == "episodic":
            episodic_store.write({
                "user_id": user_id,
                "session_id": state["session_id"],
                "summary_text": write["content"],
                "embedding": None,
                "confidence": write["confidence"]
            })

    return state
