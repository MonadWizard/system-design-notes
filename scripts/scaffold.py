#!/usr/bin/env python3
"""
Scaffolds the System Design Mastery 180-day study directory.

Idempotent: re-running will NOT overwrite a day's README.md if you've already
started writing in it (detected by presence of a marker line). It WILL make
sure assets/ dirs and missing folders exist, so it's safe to re-run after
editing this file to fix a typo in a topic/focus string.

Usage:
    python3 scripts/scaffold.py
"""
import os
import re
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PHASES = [
    {
        "id": 1, "range": "1-25", "folder": "phase-1-foundations",
        "name": "Foundations",
        "goal": "Fluency in estimation, networking, caching, and relational internals. These are the primitives every design answer rests on.",
        "exit": "You can size any system to within an order of magnitude in under 5 minutes, and explain the full path of an HTTP request from browser to database and back without notes.",
        "days": [
            (1, "Latency numbers, orders of magnitude", "Memorize the table cold; recite from blank page", False),
            (2, "Back-of-envelope: QPS, storage, bandwidth", "10 estimation drills, computed by hand", False),
            (3, "Estimation II: peak vs average, growth modeling", "Photo service + chat service sizing", False),
            (4, "TCP internals: handshake, congestion control, Nagle", "Explain why connection reuse matters", False),
            (5, "UDP, QUIC, when to abandon TCP", "Gaming, video, DNS cases", False),
            (6, "TLS: handshake, session resumption, mTLS, cert chains", "Where to terminate TLS and why", False),
            (7, "HTTP/1.1 -> HTTP/2 -> HTTP/3", "Multiplexing, head-of-line blocking", False),
            (8, "DNS deep dive: resolution, TTL, anycast, GeoDNS", "Failover via DNS and its limits", False),
            (9, "CDN architecture: PoPs, origin shield, cache keys", "Invalidation strategies", False),
            (10, "Load balancing L4 vs L7, algorithms, health checks", "Consistent-hashing load balancer", False),
            (11, "Reverse proxies, API gateways, service mesh basics", "Envoy and the sidecar model", False),
            (12, "REST design: resources, idempotency, status codes", "Pagination patterns (offset vs cursor)", False),
            (13, "gRPC, protobuf, streaming RPC, schema evolution", "When gRPC beats REST", False),
            (14, "GraphQL: resolvers, N+1, persisted queries, federation", "Tradeoffs vs REST", False),
            (15, "API versioning, deprecation, backward compatibility", "Contract testing", False),
            (16, "Caching strategies: aside, through, behind, refresh-ahead", "Where each fits", False),
            (17, "Eviction: LRU, LFU, ARC, W-TinyLFU; TTL design", "Hit-rate math", False),
            (18, "Cache failure modes: stampede, hot key, penetration", "Mitigation for each", False),
            (19, "[STAR] Redis internals: data structures, memory model, persistence", "RDB vs AOF tradeoffs", True),
            (20, "[STAR] Redis Cluster, Sentinel, Streams, Lua scripting", "Articulate your production experience", True),
            (21, "Multi-tier caching: browser -> CDN -> app -> DB", "Coherence problems", False),
            (22, "[STAR] Relational internals: storage layout, MVCC, vacuum", "Postgres specifics", True),
            (23, "Isolation levels, phantom reads, SSI, lock escalation", "Build an anomaly catalog", False),
            (24, "[STAR] Indexing: B-tree, GIN, GiST, BRIN, partial, covering", "Read query plans fluently", True),
            (25, "[MOCK #1] URL Shortener", "Mock spec", False, 1, "URL Shortener"),
        ],
    },
    {
        "id": 2, "range": "26-50", "folder": "phase-2-data-layer",
        "name": "Data Layer Mastery",
        "goal": "Choose the right storage engine for any access pattern and defend the choice under pressure.",
        "exit": "Given any access pattern, you name a storage engine, justify it against two alternatives, and state the specific cost of your choice.",
        "days": [
            (26, "[STAR] Connection pooling, PgBouncer modes, pool sizing math", "Model pool saturation failure", True),
            (27, "Read replicas, replication lag, read-your-writes", "Routing strategies", False),
            (28, "Postgres HA: streaming replication, Patroni, failover", "Split-brain risks", False),
            (29, "[STAR] Query optimization: EXPLAIN ANALYZE, join strategies", "Fix three slow queries live", True),
            (30, "Schema design: normalization vs denormalization", "When duplication is correct", False),
            (31, "LSM trees: memtable, SSTable, compaction strategies", "RocksDB, LevelDB", False),
            (32, "B-tree vs LSM: write/read/space amplification", "Choose per workload", False),
            (33, "Cassandra: ring, tunable consistency, hinted handoff", "Model data by query", False),
            (34, "DynamoDB: partition keys, GSI/LSI, adaptive capacity", "Single-table design", False),
            (35, "Hot partition problems and mitigation", "Write sharding techniques", False),
            (36, "Document stores: MongoDB, embedded vs referenced", "Aggregation pipelines", False),
            (37, "Object storage: S3 internals, consistency, multipart", "Lifecycle policies", False),
            (38, "Content-addressed storage, chunking, dedup", "Rabin fingerprinting", False),
            (39, "Distributed file systems: GFS, HDFS, Colossus", "Master/chunkserver split", False),
            (40, "Distributed SQL: Spanner, CockroachDB, TiDB, Vitess", "Tradeoffs vs sharded Postgres", False),
            (41, "Inverted indexes: construction, postings, compression", "Skip lists", False),
            (42, "Tokenization, analyzers, stemming, n-grams", "Multilingual concerns (incl. Bangla)", False),
            (43, "Scoring: TF-IDF, BM25, relevance tuning", "Precision vs recall", False),
            (44, "[STAR] Elasticsearch architecture: shards, replicas, coordination", "Shard sizing math", True),
            (45, "[STAR] ES at scale: refresh interval, bulk indexing, hot-warm-cold", "Your CDC pipeline as case study", True),
            (46, "Vector search: embeddings, HNSW, IVF, hybrid retrieval", "Modern must-know", False),
            (47, "Probabilistic structures: Bloom, Cuckoo, quotient filters", "False-positive math", False),
            (48, "Cardinality & frequency: HyperLogLog, Count-Min Sketch", "Streaming estimation", False),
            (49, "Consistent hashing, jump hash, rendezvous hashing", "Rebalancing cost analysis", False),
            (50, "[MOCK #2] Distributed Key-Value Store", "Mock spec", False, 2, "Distributed Key-Value Store"),
        ],
    },
    {
        "id": 3, "range": "51-75", "folder": "phase-3-distributed-systems-theory",
        "name": "Distributed Systems Theory",
        "goal": "Reason correctly about consistency, consensus, and partial failure. This is what separates senior from mid-level answers.",
        "exit": "You can state precisely what consistency guarantee any design provides, and what breaks under a network partition.",
        "days": [
            (51, "CAP theorem - what it actually says and doesn't", "Catalog common misuses", False),
            (52, "PACELC, latency/consistency tradeoff in practice", "Classify five real systems", False),
            (53, "Consistency models: linearizable -> eventual", "Session guarantees", False),
            (54, "Single-leader replication mechanics, failover pitfalls", "Lost update scenarios", False),
            (55, "Multi-leader replication, conflict detection", "Geo-distributed writes", False),
            (56, "Leaderless: Dynamo-style, quorums, read repair", "W+R>N math", False),
            (57, "Anti-entropy, Merkle trees, gossip protocols", "Membership management", False),
            (58, "Partitioning + secondary indexes in partitioned data", "Local vs global index", False),
            (59, "Rebalancing, request routing, service discovery", "ZooKeeper/etcd role", False),
            (60, "Consensus: Paxos conceptually, why it's hard", "Safety vs liveness", False),
            (61, "Raft: leader election, log replication, membership change", "Walk the full protocol", False),
            (62, "Split brain, fencing tokens, STONITH", "Study real outage postmortems", False),
            (63, "Distributed locks: correctness, lease expiry, Redlock debate", "When not to use them", False),
            (64, "Time: NTP drift, monotonic vs wall clock", "Clock skew bug catalog", False),
            (65, "Logical clocks: Lamport, vector clocks, version vectors", "Causality tracking", False),
            (66, "Hybrid logical clocks, TrueTime, Spanner's approach", "Bounded uncertainty", False),
            (67, "2PC: protocol, blocking problem, coordinator failure", "Why it's usually avoided", False),
            (68, "Sagas: choreography vs orchestration, compensation", "Failure semantics", False),
            (69, "[STAR] Outbox pattern, transactional messaging, CDC correctness", "Your Debezium work", True),
            (70, "Idempotency: keys, dedup windows, exactly-once illusion", "\"Effectively-once\" framing", False),
            (71, "Failure detection, phi-accrual, timeouts vs correctness", "Partial failure reasoning", False),
            (72, "Byzantine faults conceptually; when they matter", "Usually they don't - know why", False),
            (73, "Invariants, safety and liveness properties", "Design review skill", False),
            (74, "Consolidation & self-testing on Phase 3", "Explain all of it aloud, no notes", False),
            (75, "[MOCK #3] Distributed Transaction / Booking System", "Mock spec", False, 3, "Distributed Transaction / Booking System"),
        ],
    },
    {
        "id": 4, "range": "76-95", "folder": "phase-4-streaming-event-driven",
        "name": "Streaming & Event-Driven",
        "goal": "Design event-driven architectures with correct delivery semantics - a strength area worth making dominant.",
        "exit": "You can design an end-to-end event pipeline and state exactly where duplicates, reordering, and data loss can occur.",
        "days": [
            (76, "Messaging patterns: queue vs pub-sub vs log", "Semantics differ fundamentally", False),
            (77, "Delivery guarantees, ordering, backpressure", "At-least / at-most / exactly", False),
            (78, "[STAR] Kafka architecture: partitions, segments, ISR, controller", "Replication protocol", True),
            (79, "Kafka producers: batching, acks, idempotent producer", "Throughput tuning", False),
            (80, "Consumer groups, rebalancing, offset management", "Sticky assignment", False),
            (81, "Log compaction, retention, tiered storage", "Compacted topics as state", False),
            (82, "Kafka Streams / Flink: stateful stream processing", "Local state stores", False),
            (83, "Windowing: tumbling, sliding, session; watermarks", "Late data handling", False),
            (84, "Event sourcing: append-only state, replay, snapshots", "Tradeoffs", False),
            (85, "CQRS: read/write model separation, projection lag", "When it pays off", False),
            (86, "Exactly-once in streams: transactions, 2PC sinks", "Flink checkpointing", False),
            (87, "Schema registry, Avro/Protobuf evolution, compatibility", "Breaking-change policy", False),
            (88, "Dead letter queues, poison pills, retry topics", "Operational design", False),
            (89, "Alternatives: Pulsar, NATS, SQS/SNS, Kinesis", "Selection criteria", False),
            (90, "Batch vs stream: Lambda, Kappa, unified architectures", "Reprocessing strategy", False),
            (91, "Data lakes, lakehouse, Iceberg/Delta table formats", "Modern analytics stack", False),
            (92, "Columnar formats: Parquet, ORC, predicate pushdown", "Why analytics is fast", False),
            (93, "OLAP engines: ClickHouse, Druid, Pinot", "Real-time analytics", False),
            (94, "Time-series: downsampling, cardinality, retention", "Prometheus/M3 model", False),
            (95, "[MOCK #4] Real-Time Analytics Pipeline", "Mock spec", False, 4, "Real-Time Analytics Pipeline"),
        ],
    },
    {
        "id": 5, "range": "96-120", "folder": "phase-5-product-systems-1",
        "name": "Product Systems I",
        "goal": "The canonical interview questions. Pattern fluency, not memorization.",
        "exit": "You can design a feed, a chat system, and a rate limiter from cold start in 45 minutes each.",
        "days": [
            (96, "Feed systems: fanout-on-write vs read, hybrid", "Celebrity problem", False),
            (97, "Feed ranking: freshness decay, engagement signals", "Lightweight ranking", False),
            (98, "Social graph storage, adjacency, friend-of-friend", "TAO-style design", False),
            (99, "Graph databases, traversal cost, denormalized edges", "When a graph DB is right", False),
            (100, "[MOCK #5] News Feed (Twitter/Instagram)", "Mock spec", False, 5, "News Feed (Twitter/Instagram)"),
            (101, "Realtime transport: WebSocket, SSE, long-poll", "Connection scaling", False),
            (102, "Connection gateways: sticky routing, 10M+ connections", "The C10M problem", False),
            (103, "Chat: message IDs, ordering, gap detection", "Sequence number design", False),
            (104, "Delivery receipts, read state sync, multi-device", "Fanout to devices", False),
            (105, "Offline queues, message sync protocol, pull vs push", "Cold start handling", False),
            (106, "Group messaging fanout, large groups, broadcast", "Fanout amplification", False),
            (107, "Presence & typing indicators at scale", "Cheap approximations", False),
            (108, "E2E encryption: Signal protocol, key exchange", "Design implications", False),
            (109, "[STAR] Push infrastructure: APNs/FCM, tokens, retries, priorities", "Your notification system", True),
            (110, "[STAR] Notification dedup, batching, digest, quiet hours", "100M+/day architecture", True),
            (111, "[MOCK #6] WhatsApp / Messenger", "Mock spec", False, 6, "WhatsApp / Messenger"),
            (112, "Search autocomplete: tries, top-k, prefix sharding", "Personalization", False),
            (113, "Search ranking pipeline: retrieval -> ranking -> blending", "Two-stage architecture", False),
            (114, "Web crawler: frontier, politeness, dedup, freshness", "Distributed crawl", False),
            (115, "Near-duplicate detection: SimHash, MinHash, shingling", "Dedup at scale", False),
            (116, "Rate limiting: token/leaky bucket, sliding window", "Algorithm comparison", False),
            (117, "Distributed rate limiting: Redis-based, local+global hybrid", "Accuracy vs latency", False),
            (118, "API abuse: bot detection, fingerprinting, CAPTCHA", "Adversarial thinking", False),
            (119, "DDoS mitigation layers, scrubbing, edge rules", "Defense in depth", False),
            (120, "[MOCK #7] Distributed Rate Limiter + Abuse Defense", "Mock spec", False, 7, "Distributed Rate Limiter + Abuse Defense"),
        ],
    },
    {
        "id": 6, "range": "121-145", "folder": "phase-6-product-systems-2",
        "name": "Product Systems II",
        "goal": "The harder, less-rehearsed problems where most candidates thin out.",
        "exit": "No common FAANG design question is unfamiliar territory.",
        "days": [
            (121, "Video upload, chunked resumable upload, validation", "Ingest pipeline", False),
            (122, "Transcoding: ladders, codecs, GPU farms, orchestration", "Cost optimization", False),
            (123, "Packaging: HLS, DASH, CMAF, DRM basics", "Segment design", False),
            (124, "Adaptive bitrate: player heuristics, buffer models", "QoE metrics", False),
            (125, "CDN at Netflix scale: Open Connect, ISP embedding", "Why they built it", False),
            (126, "Live streaming: ingest, LL-HLS, WebRTC, fanout tree", "Latency budget", False),
            (127, "[MOCK #8] YouTube / Netflix", "Mock spec", False, 8, "YouTube / Netflix"),
            (128, "Geospatial indexing: geohash, quadtree, S2, H3", "Query patterns", False),
            (129, "Proximity search, k-nearest, dynamic objects", "Index update cost", False),
            (130, "Ride matching: supply/demand, dispatch, surge", "Optimization loop", False),
            (131, "ETA prediction, routing, map-matching", "Data dependencies", False),
            (132, "[MOCK #9] Uber / Lyft Dispatch", "Mock spec", False, 9, "Uber / Lyft Dispatch"),
            (133, "Inventory & booking: holds, TTL reservations, oversell", "Consistency choices", False),
            (134, "Payments: double-entry ledger, immutability, reconciliation", "Correctness first", False),
            (135, "Payment flows: authorization, capture, refund, chargeback", "Idempotency keys", False),
            (136, "Fraud detection: rules + ML, velocity checks, graph signals", "Realtime scoring", False),
            (137, "[MOCK #10] Payment / Ledger System", "Mock spec", False, 10, "Payment / Ledger System"),
            (138, "Collaborative editing: operational transform mechanics", "Google Docs lineage", False),
            (139, "CRDTs: state-based vs op-based, common types", "Convergence properties", False),
            (140, "Cursor/presence sync, undo in collaborative context", "Hard edge cases", False),
            (141, "File sync: delta sync, conflict resolution, versioning", "Dropbox model", False),
            (142, "Distributed cron & job scheduling, DAG engines, backfills", "Airflow-class systems", False),
            (143, "Workflow engines: Temporal/Cadence, durable execution", "Modern pattern", False),
            (144, "Multi-tenancy: isolation models, noisy neighbor, quotas", "SaaS architecture", False),
            (145, "[MOCK #11] Google Drive / Collaborative Docs", "Mock spec", False, 11, "Google Drive / Collaborative Docs"),
        ],
    },
    {
        "id": 7, "range": "146-160", "folder": "phase-7-ml-modern-infra",
        "name": "ML & Modern Infrastructure",
        "goal": "Cover the topics that increasingly appear in 2026-era loops and that most candidates cannot handle.",
        "exit": "You can design an ML-serving or RAG system without hedging, and you discuss cost unprompted.",
        "days": [
            (146, "Recommendation architecture: candidate gen -> ranking -> policy", "Multi-stage design", False),
            (147, "Feature stores: online/offline parity, point-in-time correctness", "Training-serving skew", False),
            (148, "Embedding retrieval at scale, ANN serving", "Vector DB in production", False),
            (149, "Model serving: batching, GPU utilization, latency budgets", "Inference infrastructure", False),
            (150, "A/B testing infra: assignment, metrics, guardrails, interference", "Experimentation platform", False),
            (151, "[MOCK #12] Recommendation System", "Mock spec", False, 12, "Recommendation System"),
            (152, "LLM serving: KV cache, continuous batching, speculative decoding", "Increasingly asked", False),
            (153, "RAG architecture: chunking, retrieval, reranking, evaluation", "Modern design question", False),
            (154, "Vector DB internals: HNSW tuning, filtering, freshness", "Tradeoffs", False),
            (155, "Prompt/context pipelines, caching, cost control", "Practical concerns", False),
            (156, "[MOCK #13] LLM-Powered Product (RAG at scale)", "Mock spec", False, 13, "LLM-Powered Product (RAG at scale)"),
            (157, "Kubernetes for design interviews: scheduling, HPA, operators", "Infra literacy", False),
            (158, "Service mesh, sidecars, mTLS, traffic shaping", "When it's overkill", False),
            (159, "Serverless architecture, cold starts, edge compute", "Fit and misfit", False),
            (160, "Cost engineering: unit economics, egress, tiering, spot", "Senior-level signal", False),
        ],
    },
    {
        "id": 8, "range": "161-175", "folder": "phase-8-reliability-operations",
        "name": "Reliability & Operations",
        "goal": "Demonstrate the operational maturity that distinguishes senior candidates. Strong area for you - make it dominant.",
        "exit": "Every design you produce handles partial failure by default, without being asked.",
        "days": [
            (161, "SLI/SLO/SLA, error budgets, nines math", "Availability arithmetic", False),
            (162, "Observability: metrics vs logs vs traces, cardinality traps", "Cost of telemetry", False),
            (163, "Distributed tracing, sampling, context propagation", "OpenTelemetry", False),
            (164, "Alerting design, symptom vs cause, on-call, runbooks", "Incident command", False),
            (165, "Cascading failures, retry storms, thundering herd", "Jitter, retry budgets", False),
            (166, "Load shedding, admission control, priority queues, brownout", "Graceful degradation", False),
            (167, "Circuit breakers, bulkheads, timeout hierarchies", "Latency budgets", False),
            (168, "Chaos engineering, fault injection, game days", "Netflix lineage", False),
            (169, "Capacity planning, autoscaling, headroom, load testing", "Forecasting", False),
            (170, "Zero-downtime deploys: blue-green, canary, progressive rollout", "Automated rollback", False),
            (171, "[STAR] Online schema migration, expand-contract, dual-write, backfill", "Your Postgres depth", True),
            (172, "DR: RPO/RTO, backup strategy, region evacuation, drills", "Testing recovery", False),
            (173, "Security: OAuth2/OIDC, JWT pitfalls, session design, zero trust", "AuthN/AuthZ design", False),
            (174, "Encryption at rest/transit, KMS, key rotation, PII handling", "Compliance-aware design", False),
            (175, "[MOCK #14] Monitoring / Observability Platform", "Mock spec", False, 14, "Monitoring / Observability Platform"),
        ],
    },
    {
        "id": 9, "range": "176-180", "folder": "phase-9-interview-craft",
        "name": "Interview Craft & Loop Simulation",
        "goal": "Convert knowledge into performance under time pressure.",
        "exit": "Full onsite loop completed with no rubric dimension below 4.",
        "days": [
            (176, "45-min framework, timeboxing, diagram discipline, pushback handling", "Drill to reflex", False),
            (177, "Your systems as stories: notification platform, CDC/ES pipeline", "5-min narratives with real numbers", False),
            (178, "[MOCK #15 + #16] Google-style + Amazon-style (LP-integrated)", "Back-to-back", False, "15-16", "Google-style + Amazon-style (LP-integrated)"),
            (179, "[MOCK #17 + #18] Meta-style + Netflix-style (resilience)", "Back-to-back", False, "17-18", "Meta-style + Netflix-style (resilience)"),
            (180, "[MOCK #19 + #20] Full onsite loop, unseen problems, scored", "Final calibration", False, "19-20", "Full onsite loop (x2, unseen)"),
        ],
    },
]

MOCK_LIST = [
    (1, 25, "URL Shortener", "Estimation, hashing, cache design, read-heavy scaling"),
    (2, 50, "Distributed Key-Value Store", "Partitioning, replication, consistency, storage engine choice"),
    (3, 75, "Distributed Transaction / Booking System", "Sagas, isolation, inventory consistency, failure handling"),
    (4, 95, "Real-Time Analytics Pipeline", "Streaming, windowing, OLAP storage, late data"),
    (5, 100, "News Feed (Twitter/Instagram)", "Fanout strategy, ranking, celebrity problem, cache layers"),
    (6, 111, "WhatsApp / Messenger", "Connection scaling, ordering, multi-device sync, offline"),
    (7, 120, "Distributed Rate Limiter + Abuse Defense", "Consistency vs latency, adversarial design"),
    (8, 127, "YouTube / Netflix", "Transcoding pipeline, CDN strategy, ABR, storage economics"),
    (9, 132, "Uber / Lyft Dispatch", "Geospatial indexing, matching, realtime updates"),
    (10, 137, "Payment / Ledger System", "Correctness, idempotency, double-entry, reconciliation"),
    (11, 145, "Google Drive / Collaborative Docs", "Sync protocol, conflict resolution, CRDT/OT, versioning"),
    (12, 151, "Recommendation System", "Multi-stage retrieval, feature stores, serving latency"),
    (13, 156, "LLM-Powered Product (RAG at scale)", "Retrieval, cost, latency, evaluation"),
    (14, 175, "Monitoring / Observability Platform", "Write volume, cardinality, time-series storage, query"),
    (15, 178, "Google-style (unseen)", "Scale + algorithmic depth"),
    (16, 178, "Amazon-style (unseen)", "Ops excellence + Leadership Principles woven in"),
    (17, 179, "Meta-style (unseen)", "Product sense + speed"),
    (18, 179, "Netflix-style (unseen)", "Resilience + degradation"),
    (19, 180, "Full loop - design 1 (unseen)", "Everything"),
    (20, 180, "Full loop - design 2 (unseen), under fatigue", "Everything, under fatigue"),
]


def slugify(text, max_words=8):
    text = re.sub(r"\[.*?\]", "", text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    words = [w for w in text.replace("-", " ").split() if w][:max_words]
    return "-".join(words).strip("-")


def write_if_absent(path, content):
    if os.path.exists(path):
        return False
    with open(path, "w") as f:
        f.write(content)
    return True


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


def day_readme(day, phase, topic, focus, is_star, mock_filenames=None):
    lines = [
        f"# Day {day} - {topic}",
        "",
        f"**Phase:** {phase['id']} - {phase['name']} (Days {phase['range']})",
        f"**Focus / Deliverable:** {focus}",
        "",
    ]
    if is_star:
        lines += [
            "> **[STAR] Strength day** - you likely already know this from production experience. "
            "Treat today as articulation rehearsal: explain it aloud as if teaching, and time yourself. "
            "Do not treat it as new learning.",
            "",
        ]
    if mock_filenames:
        refs = " and ".join(f"`../../mocks/{fn}`" for fn in mock_filenames)
        lines += [
            f"> **Mock day.** Run this as a timed 60-minute mock using the protocol in "
            f"`../../mocks/MOCK-PROTOCOL.md`. Fill in the scorecard in {refs} afterward.",
            "",
        ]
    lines += [
        "- **Date started:**",
        "- **Date completed:**",
        "- **Status:** [ ] Not started &nbsp;/&nbsp; [ ] In progress &nbsp;/&nbsp; [ ] Done",
        "",
        "---",
        "",
        "## 1. Study Notes (90 min)",
        "<!-- Read/watch the day's material. Notes in your own words, not copy-paste. -->",
        "",
        "",
        "",
        "## 2. Active Recall (30 min)",
        "<!-- Close your notes. Explain the topic aloud as if teaching. Record yourself if possible. -->",
        "",
        "",
        "",
        "## 3. Application (45 min)",
        "<!-- Sketch a design, work a numeric problem, or trace a real system. -->",
        "<!-- Save diagrams / .excalidraw files / screenshots into ./assets/ and link them below. -->",
        "",
        "",
        "",
        "## 4. Notes Summary (15 min)",
        "<!-- 5-10 lines, in your own words. This is what you'd re-read the night before an interview. -->",
        "",
        "",
        "",
        "## Resources used today",
        "<!-- Books, blog posts, videos, papers - with links. -->",
        "",
        "",
        "",
        "## Diagrams / assets",
        "<!-- List files saved in ./assets/ here for quick reference. -->",
        "",
    ]
    return "\n".join(lines)


def mock_protocol_doc():
    return textwrap.dedent("""\
        # Mock Interview Protocol

        Every mock in this curriculum runs the same 60-minute protocol, so performance is
        comparable across all 20 mocks over the 180 days.

        ## Structure

        | Segment | Time | What happens |
        |---|---|---|
        | Problem statement | 2 min | A deliberately vague one-liner, as a real interviewer gives |
        | Requirements gathering | 5-8 min | You ask clarifying questions. Only what you ask gets answered. Silence costs you. |
        | Estimation | 5 min | You compute scale aloud. Arithmetic and assumptions are checked. |
        | High-level design | 10-12 min | Box diagram, named components, justification for each |
        | Deep dive | 15-20 min | 2-3 components chosen - often the ones you seem least comfortable with |
        | Curveball | 5 min | A constraint changes mid-interview (10x traffic, new region, component failure) |
        | Bottlenecks & wrap | 5 min | You self-identify weaknesses before they're pointed out |
        | Scoring & feedback | 10 min | Full rubric, specific fixes, next assignment |

        ## Interviewer behavior to simulate

        - Mostly silent - you drive the interview.
        - Interrupts with "why not X instead?" and pushes until you defend or correctly concede.
        - Lets you go down a wrong path for a while before questioning it (real interviewers do this).
        - Asks "what breaks first at 100x?" on nearly every design.
        - At least one question per mock lands outside your comfort zone.
        - Occasionally proposes a worse alternative to test whether you cave under confident pushback.

        ## Progression targets

        | Mock range | Target average | Meaning |
        |---|---|---|
        | 1-5 | >= 3.0 | Competent, gaps expected |
        | 6-11 | >= 3.7 | Approaching hire signal |
        | 12-18 | >= 4.2 | Solid hire signal |
        | 19-20 | No dimension below 4 | Ready |

        See `../PROGRESS.md` (Appendix A rubric) for the full per-dimension scoring definitions,
        and `SCORE-TEMPLATE.md` for the blank scorecard used in each `mock-NN-*-scorecard.md` file.
        """)


def mock_score_template():
    dims = [
        "Requirements & scoping", "Estimation", "High-level design", "Data modeling",
        "Deep dive depth", "Tradeoff articulation", "Scalability & bottlenecks",
        "Reliability & failure", "Adaptability", "Communication",
    ]
    rows = "\n".join(f"| {d} | | |" for d in dims)
    return textwrap.dedent(f"""\
        ## Scorecard

        **Date:** &nbsp; **Duration:** &nbsp; **Self-graded / peer-graded / AI-graded:**

        | Dimension | Score (1-5) | Notes |
        |---|---|---|
        {rows}

        **Average:**

        ### The three things that cost the most points



        ### Exact replacement phrasing for weak statements I made



        ### Targeted assignment before the next mock


        """)


def mock_file(mock_num, day, problem, skills):
    slug = slugify(problem, max_words=6)
    return f"mock-{mock_num:02d}-{slug}.md", textwrap.dedent(f"""\
        # Mock #{mock_num} - {problem}

        **Scheduled:** Day {day}
        **Primary skills tested:** {skills}

        Run using the protocol in `MOCK-PROTOCOL.md`.

        """) + mock_score_template()


def main():
    created_dirs = 0
    created_files = 0

    mock_filenames = {}
    for mock_num, day, problem, skills in MOCK_LIST:
        fname, _ = mock_file(mock_num, day, problem, skills)
        mock_filenames[mock_num] = fname

    def resolve_mock_filenames(mock_num):
        if mock_num is None:
            return None
        nums = [int(x) for x in str(mock_num).split("-")]
        return [mock_filenames[n] for n in nums]

    for phase in PHASES:
        phase_dir = os.path.join(ROOT, phase["folder"])
        ensure_dir(phase_dir)

        phase_readme_path = os.path.join(phase_dir, "README.md")
        if write_if_absent(phase_readme_path, textwrap.dedent(f"""\
            # Phase {phase['id']} - {phase['name']} (Days {phase['range']})

            **Goal:** {phase['goal']}

            **Exit criteria:** {phase['exit']}

            Day folders in this phase:

            """) + "\n".join(f"- [Day {d[0]}]({'day-%03d-%s' % (d[0], slugify(d[1]))}/README.md) - {d[1]}" for d in phase["days"])):
            created_files += 1

        for entry in phase["days"]:
            day, topic, focus, is_star = entry[0], entry[1], entry[2], entry[3]
            mock_num = entry[4] if len(entry) > 4 else None

            day_slug = slugify(topic)
            day_dir = os.path.join(phase_dir, f"day-{day:03d}-{day_slug}")
            assets_dir = os.path.join(day_dir, "assets")
            ensure_dir(day_dir)
            if ensure_dir(assets_dir) is None:
                created_dirs += 1
            gitkeep = os.path.join(assets_dir, ".gitkeep")
            write_if_absent(gitkeep, "")

            readme_path = os.path.join(day_dir, "README.md")
            content = day_readme(day, phase, topic, focus, is_star, resolve_mock_filenames(mock_num))
            if write_if_absent(readme_path, content):
                created_files += 1

    mocks_dir = os.path.join(ROOT, "mocks")
    ensure_dir(mocks_dir)
    if write_if_absent(os.path.join(mocks_dir, "MOCK-PROTOCOL.md"), mock_protocol_doc()):
        created_files += 1

    for mock_num, day, problem, skills in MOCK_LIST:
        fname, content = mock_file(mock_num, day, problem, skills)
        if write_if_absent(os.path.join(mocks_dir, fname), content):
            created_files += 1

    print(f"Done. Files created this run: {created_files}")


if __name__ == "__main__":
    main()
