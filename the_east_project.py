"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                         T H E   E A S T   P R O J E C T                     ║
║                    System Architecture & Core Implementation                 ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  Author      : Infinite-Networker                                            ║
║  Org         : DougleBot                                                     ║
║  Program     : Programming with Generative AI Apprenticeship                 ║
║  Version     : 2.0.0                                                         ║
║  Architecture: Three-Pillar Self-Learning System                             ║
╚══════════════════════════════════════════════════════════════════════════════╝

OVERVIEW
────────
The East Project is a resilient, self-learning architecture that merges a
robust Software Engineering backbone with Adaptive Intelligence. Built through
Systems Thinking, it processes real-world workloads and dynamically evolves
through performance feedback — getting smarter with every single cycle.

THREE PILLARS
─────────────
  [01] Software Engineering  → EastCoreBackbone       (The Engine)
  [02] Artificial Intelligence→ EastAdaptiveIntelligence (The Brain)
  [03] Systems Thinking      → TheEastProject          (The Orchestrator)
"""

from __future__ import annotations

import logging
import random
import time
from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

# ─────────────────────────────────────────────────────────────────────────────
#  LOGGING SETUP  ·  Software Engineering Principle: Reliable Observability
# ─────────────────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  [%(levelname)-8s]  %(name)s  →  %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("TheEastProject")


# ─────────────────────────────────────────────────────────────────────────────
#  DATA STRUCTURES
# ─────────────────────────────────────────────────────────────────────────────

@dataclass
class CycleRecord:
    """Immutable record of a single system execution cycle."""
    cycle_id:     int
    task_id:      str
    timestamp:    str
    success:      bool
    delta:        float
    confidence:   float
    status:       str


@dataclass
class HealthReport:
    """Structured snapshot of the EastCoreBackbone's operational health."""
    version:         str
    status:          str
    tasks_processed: int
    tasks_failed:    int
    success_rate:    float
    uptime_seconds:  float


@dataclass
class IntelligenceState:
    """Structured snapshot of the EastAdaptiveIntelligence's current state."""
    confidence_level: float
    cycles_run:       int
    trend:            str
    recent_history:   list[CycleRecord] = field(default_factory=list)


# ─────────────────────────────────────────────────────────────────────────────
#  PILLAR 01 — SOFTWARE ENGINEERING
#  EastCoreBackbone · The Engine
# ─────────────────────────────────────────────────────────────────────────────

class EastCoreBackbone:
    """
    SOFTWARE ENGINEERING [Pillar 01] — The Engine.

    Responsibility: Building and maintaining a system that works reliably
    in real-world environments. Handles structured workload processing with
    automated health monitoring, structured logging, and failure reporting.

    Architecture Note (from System Architecture Doc §2.A):
        This module serves as the functional foundation of the project.
        It manages data tasks and returns status updates based on the
        'health' of the backbone.
    """

    def __init__(self, version: str = "2.0.0") -> None:
        self.version:          str   = version
        self.is_healthy:       bool  = True
        self.tasks_processed:  int   = 0
        self.tasks_failed:     int   = 0
        self._boot_time:       float = time.time()
        logger.info(f"EastCoreBackbone v{self.version} — engine online.")

    # ── Core Workload Processing ──────────────────────────────────────────────

    def process_workload(self, task_id: str) -> bool:
        """
        Attempt to process an incoming workload task.

        Health Monitoring:
            - Healthy backbone   → logs success, increments processed count.
            - Unhealthy backbone → logs error, increments failed count, returns False.

        Returns:
            bool: True if processed successfully, False if backbone is degraded.
        """
        if not self.is_healthy:
            logger.error(
                f"Task '{task_id}' FAILED — backbone is in a degraded state. "
                f"Entering recovery phase."
            )
            self.tasks_failed += 1
            return False

        logger.info(
            f"Task '{task_id}' processed successfully by EastCore v{self.version}."
        )
        self.tasks_processed += 1
        return True

    # ── Health & Diagnostics ─────────────────────────────────────────────────

    def get_health_report(self) -> HealthReport:
        """Return a full structured health snapshot of the backbone."""
        total = self.tasks_processed + self.tasks_failed
        return HealthReport(
            version=self.version,
            status="HEALTHY" if self.is_healthy else "DEGRADED",
            tasks_processed=self.tasks_processed,
            tasks_failed=self.tasks_failed,
            success_rate=round(
                (self.tasks_processed / max(1, total)) * 100, 2
            ),
            uptime_seconds=round(time.time() - self._boot_time, 2),
        )

    def simulate_fault(self) -> None:
        """Inject a fault into the backbone to trigger recovery mode."""
        self.is_healthy = False
        logger.warning("Fault injected — backbone entering DEGRADED state.")

    def recover(self) -> None:
        """Restore the backbone to a healthy state."""
        self.is_healthy = True
        logger.info("Backbone recovered — system health restored.")

    def __repr__(self) -> str:
        r = self.get_health_report()
        return (
            f"<EastCoreBackbone v{r.version} | {r.status} | "
            f"processed={r.tasks_processed} failed={r.tasks_failed} "
            f"rate={r.success_rate}%>"
        )


# ─────────────────────────────────────────────────────────────────────────────
#  PILLAR 02 — ARTIFICIAL INTELLIGENCE
#  EastAdaptiveIntelligence · The Brain
# ─────────────────────────────────────────────────────────────────────────────

class EastAdaptiveIntelligence:
    """
    ARTIFICIAL INTELLIGENCE [Pillar 02] — The Brain.

    Responsibility: Designing systems capable of learning and adapting based on
    data rather than relying solely on static logic.

    Architecture Note (from System Architecture Doc §2.B):
        - Confidence Scoring: dynamic confidence_level fluctuates based on outcomes.
        - Feedback Loop: Success → +0.05 | Failure → -0.15
        - Optimization: Intelligence levels stay within defined range [0.0 → 2.0].

    Design Decision — Asymmetric Learning:
        The penalty (-0.15) is 3× the reward (+0.05). This mirrors real-world
        learning — failures carry more signal than successes, forcing the system
        to earn its confidence one step at a time.
    """

    CONFIDENCE_MAX: float = 2.0
    CONFIDENCE_MIN: float = 0.0
    REWARD:         float = 0.05   # Success reward
    PENALTY:        float = 0.15   # Failure penalty (asymmetric — intentional)

    def __init__(self) -> None:
        self.confidence_level: float        = 1.0   # Neutral starting point
        self.cycles_run:       int          = 0
        self._history:         list[CycleRecord] = []
        logger.info(
            f"EastAdaptiveIntelligence — brain initialized at confidence {self.confidence_level}."
        )

    # ── Core Adaptation Logic ─────────────────────────────────────────────────

    def analyze_and_adapt(self, outcome: bool, task_id: str = "") -> float:
        """
        Core adaptive intelligence loop — learn from every cycle outcome.

        Feedback Loop (Architecture Doc §2.B):
            Success: confidence_level += 0.05
            Failure: confidence_level -= 0.15
            Bounds:  clamped to [0.0, 2.0]

        Args:
            outcome: True = success, False = failure.
            task_id: The task identifier for record-keeping.

        Returns:
            float: Updated confidence_level after adaptation.
        """
        delta = self.REWARD if outcome else -self.PENALTY
        self.confidence_level = max(
            self.CONFIDENCE_MIN,
            min(self.CONFIDENCE_MAX, self.confidence_level + delta),
        )
        self.confidence_level = round(self.confidence_level, 2)
        self.cycles_run += 1

        record = CycleRecord(
            cycle_id=self.cycles_run,
            task_id=task_id,
            timestamp=datetime.now().strftime("%H:%M:%S"),
            success=outcome,
            delta=delta,
            confidence=self.confidence_level,
            status="Resilient" if outcome else "Recovering",
        )
        self._history.append(record)

        logger.info(
            f"Intelligence adapted | delta={'+' if delta >= 0 else ''}{delta} | "
            f"confidence={self.confidence_level:.2f} | "
            f"trend={self._compute_trend()}"
        )
        return self.confidence_level

    # ── State & Diagnostics ───────────────────────────────────────────────────

    def _compute_trend(self) -> str:
        """Compute the direction of recent confidence movement."""
        if len(self._history) < 2:
            return "STABLE"
        last = self._history[-1].confidence
        prev = self._history[-2].confidence
        if last > prev:
            return "RISING ▲"
        if last < prev:
            return "FALLING ▼"
        return "STABLE →"

    def get_intelligence_state(self) -> IntelligenceState:
        """Return a full structured snapshot of current intelligence metrics."""
        return IntelligenceState(
            confidence_level=self.confidence_level,
            cycles_run=self.cycles_run,
            trend=self._compute_trend(),
            recent_history=self._history[-5:],  # Last 5 cycle records
        )

    def get_full_history(self) -> list[CycleRecord]:
        """Return the complete cycle history."""
        return self._history.copy()

    def __repr__(self) -> str:
        s = self.get_intelligence_state()
        return (
            f"<EastAdaptiveIntelligence | confidence={s.confidence_level:.2f} | "
            f"cycles={s.cycles_run} | trend={s.trend}>"
        )


# ─────────────────────────────────────────────────────────────────────────────
#  PILLAR 03 — SYSTEMS THINKING
#  TheEastProject · The Orchestrator
# ─────────────────────────────────────────────────────────────────────────────

class TheEastProject:
    """
    SYSTEMS THINKING [Pillar 03] — The Orchestrator.

    Responsibility: Connecting individual components into a coherent, resilient,
    and unified architecture.

    Architecture Note (from System Architecture Doc §4):
        Initialized as a unified class that instantiates both the engine and the
        brain simultaneously to ensure architectural integrity. When the backbone
        reports an unhealthy state, the project enters a 'Recovering' phase to
        maintain overall system resilience.

    Operational Workflow (Architecture Doc §3):
        Step 1 — Workload Input : Data enters via EastCoreBackbone.
        Step 2 — Processing     : Engine processes workload, logs result.
        Step 3 — Adaptation     : EastAdaptiveIntelligence analyzes outcome.
        Step 4 — Output         : Returns 'Resilient' or 'Recovering' status
                                  with updated intelligence metric.
    """

    VERSION = "2.0.0"

    def __init__(self) -> None:
        # Instantiate both components simultaneously — architectural integrity
        self.engine = EastCoreBackbone(version=self.VERSION)
        self.brain  = EastAdaptiveIntelligence()
        self._total_cycles: int = 0
        logger.info(
            "═══ TheEastProject initialized — all systems online. ═══"
        )

    # ── Core System Cycle (Architecture Doc §3) ───────────────────────────────

    def execute_system_cycle(self, data_input: str) -> dict:
        """
        Core execution loop — the full 4-step operational workflow.

        Integrates EastCoreBackbone and EastAdaptiveIntelligence into one
        unified real-world solution cycle. Every cycle is fully observable.

        Args:
            data_input: Task identifier / workload descriptor.

        Returns:
            dict: Holistic system snapshot with status, metrics, and diagnostics.
        """
        self._total_cycles += 1

        # Step 1 & 2 — Workload Input + Processing
        success = self.engine.process_workload(data_input)

        # Step 3 — Adaptation
        new_intelligence = self.brain.analyze_and_adapt(success, task_id=data_input)

        # Step 4 — Output: holistic system snapshot
        return {
            "task_id":             data_input,
            "status":              "Resilient" if success else "Recovering",
            "intelligence_metric": new_intelligence,
            "backbone":            self.engine.get_health_report(),
            "intelligence":        self.brain.get_intelligence_state(),
            "total_system_cycles": self._total_cycles,
        }

    def run_data_stream(self, stream: list[str]) -> list[dict]:
        """
        Process a full data stream — real-world batch workload simulation.

        Each task in the stream passes through the complete 4-step system cycle,
        ensuring the architecture learns and evolves across every single task.

        Args:
            stream: List of task identifiers to process sequentially.

        Returns:
            list[dict]: Full cycle result for every task in the stream.
        """
        logger.info(
            f"Data stream initiated — {len(stream)} tasks queued for processing."
        )
        results = []
        for task in stream:
            result = self.execute_system_cycle(task)
            results.append(result)
        logger.info(
            f"Stream complete — {len(stream)} cycles executed. "
            f"Final intelligence: {self.brain.confidence_level:.2f}"
        )
        return results

    def get_system_summary(self) -> dict:
        """Return a complete top-level summary of the entire system state."""
        health      = self.engine.get_health_report()
        intelligence = self.brain.get_intelligence_state()
        return {
            "project":      "The East Project",
            "version":      self.VERSION,
            "total_cycles": self._total_cycles,
            "backbone":     health,
            "intelligence": intelligence,
            "architect":    "Infinite-Networker @ DougleBot",
        }

    def __repr__(self) -> str:
        return (
            f"<TheEastProject v{self.VERSION} | "
            f"cycles={self._total_cycles} | "
            f"engine={self.engine.get_health_report().status} | "
            f"confidence={self.brain.confidence_level:.2f}>"
        )


# ─────────────────────────────────────────────────────────────────────────────
#  ENTRY POINT — Initialization & Simulation
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n" + "═" * 70)
    print("   T H E   E A S T   P R O J E C T   ·   System Initialization")
    print("═" * 70 + "\n")

    # ── Initialize the system
    east_project = TheEastProject()

    print("\n" + "─" * 70)
    print("  PHASE 1 — Single Cycle Execution")
    print("─" * 70)

    # ── Single cycle: the fundamental operation
    result = east_project.execute_system_cycle("EP-DATA-STREAM-001")
    print(f"\n  Status            : {result['status']}")
    print(f"  Intelligence Metric: {result['intelligence_metric']}")
    print(f"  Backbone Health   : {result['backbone'].status}")

    print("\n" + "─" * 70)
    print("  PHASE 2 — Data Stream Processing")
    print("─" * 70)

    # ── Multi-task stream: real-world batch workload
    stream = [
        "EP-DATA-STREAM-002",
        "EP-DATA-STREAM-003",
        "EP-DATA-STREAM-004",
        "EP-DATA-STREAM-005",
    ]
    stream_results = east_project.run_data_stream(stream)
    for r in stream_results:
        bar_pct = int((r["intelligence_metric"] / 2.0) * 20)
        bar = "█" * bar_pct + "░" * (20 - bar_pct)
        print(
            f"  [{r['status']:>10}]  {r['task_id']}  "
            f"intelligence [{bar}] {r['intelligence_metric']:.2f}"
        )

    print("\n" + "─" * 70)
    print("  PHASE 3 — Fault Injection & Recovery (Architecture Doc §4)")
    print("─" * 70)

    # ── Fault injection test — simulates 'Recovering' phase
    east_project.engine.simulate_fault()
    fault_result = east_project.execute_system_cycle("EP-FAULT-TEST-001")
    print(f"\n  Fault Status  : {fault_result['status']}")
    print(f"  Confidence    : {fault_result['intelligence_metric']}")
    east_project.engine.recover()
    recover_result = east_project.execute_system_cycle("EP-RECOVERY-001")
    print(f"  Recovery Status: {recover_result['status']}")
    print(f"  Confidence     : {recover_result['intelligence_metric']}")

    print("\n" + "─" * 70)
    print("  SYSTEM SUMMARY")
    print("─" * 70)

    summary = east_project.get_system_summary()
    health  = summary["backbone"]
    intel   = summary["intelligence"]
    print(f"\n  Project        : {summary['project']}  v{summary['version']}")
    print(f"  Total Cycles   : {summary['total_cycles']}")
    print(f"  Tasks Processed: {health.tasks_processed}")
    print(f"  Tasks Failed   : {health.tasks_failed}")
    print(f"  Success Rate   : {health.success_rate}%")
    print(f"  Confidence     : {intel.confidence_level:.2f} / 2.00")
    print(f"  Trend          : {intel.trend}")
    print(f"  Architect      : {summary['architect']}")
    print("\n" + "═" * 70 + "\n")
