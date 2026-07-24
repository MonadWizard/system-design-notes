# Phase 3 - Distributed Systems Theory (Days 51-75)

**Goal:** Reason correctly about consistency, consensus, and partial failure. This is what separates senior from mid-level answers.

**Exit criteria:** You can state precisely what consistency guarantee any design provides, and what breaks under a network partition.

Day folders in this phase:

- [Day 51](day-051-cap-theorem-what-it-actually-says-and-doesnt/README.md) - CAP theorem - what it actually says and doesn't
- [Day 52](day-052-pacelc-latencyconsistency-tradeoff-in-practice/README.md) - PACELC, latency/consistency tradeoff in practice
- [Day 53](day-053-consistency-models-linearizable-eventual/README.md) - Consistency models: linearizable -> eventual
- [Day 54](day-054-single-leader-replication-mechanics-failover-pitfalls/README.md) - Single-leader replication mechanics, failover pitfalls
- [Day 55](day-055-multi-leader-replication-conflict-detection/README.md) - Multi-leader replication, conflict detection
- [Day 56](day-056-leaderless-dynamo-style-quorums-read-repair/README.md) - Leaderless: Dynamo-style, quorums, read repair
- [Day 57](day-057-anti-entropy-merkle-trees-gossip-protocols/README.md) - Anti-entropy, Merkle trees, gossip protocols
- [Day 58](day-058-partitioning-secondary-indexes-in-partitioned-data/README.md) - Partitioning + secondary indexes in partitioned data
- [Day 59](day-059-rebalancing-request-routing-service-discovery/README.md) - Rebalancing, request routing, service discovery
- [Day 60](day-060-consensus-paxos-conceptually-why-its-hard/README.md) - Consensus: Paxos conceptually, why it's hard
- [Day 61](day-061-raft-leader-election-log-replication-membership-change/README.md) - Raft: leader election, log replication, membership change
- [Day 62](day-062-split-brain-fencing-tokens-stonith/README.md) - Split brain, fencing tokens, STONITH
- [Day 63](day-063-distributed-locks-correctness-lease-expiry-redlock-debate/README.md) - Distributed locks: correctness, lease expiry, Redlock debate
- [Day 64](day-064-time-ntp-drift-monotonic-vs-wall-clock/README.md) - Time: NTP drift, monotonic vs wall clock
- [Day 65](day-065-logical-clocks-lamport-vector-clocks-version-vectors/README.md) - Logical clocks: Lamport, vector clocks, version vectors
- [Day 66](day-066-hybrid-logical-clocks-truetime-spanners-approach/README.md) - Hybrid logical clocks, TrueTime, Spanner's approach
- [Day 67](day-067-2pc-protocol-blocking-problem-coordinator-failure/README.md) - 2PC: protocol, blocking problem, coordinator failure
- [Day 68](day-068-sagas-choreography-vs-orchestration-compensation/README.md) - Sagas: choreography vs orchestration, compensation
- [Day 69](day-069-outbox-pattern-transactional-messaging-cdc-correctness/README.md) - [STAR] Outbox pattern, transactional messaging, CDC correctness
- [Day 70](day-070-idempotency-keys-dedup-windows-exactly-once-illusion/README.md) - Idempotency: keys, dedup windows, exactly-once illusion
- [Day 71](day-071-failure-detection-phi-accrual-timeouts-vs-correctness/README.md) - Failure detection, phi-accrual, timeouts vs correctness
- [Day 72](day-072-byzantine-faults-conceptually-when-they-matter/README.md) - Byzantine faults conceptually; when they matter
- [Day 73](day-073-invariants-safety-and-liveness-properties/README.md) - Invariants, safety and liveness properties
- [Day 74](day-074-consolidation-self-testing-on-phase-3/README.md) - Consolidation & self-testing on Phase 3
- [Day 75](day-075-distributed-transaction-booking-system/README.md) - [MOCK #3] Distributed Transaction / Booking System