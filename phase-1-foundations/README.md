# Phase 1 - Foundations (Days 1-25)

**Goal:** Fluency in estimation, networking, caching, and relational internals. These are the primitives every design answer rests on.

**Exit criteria:** You can size any system to within an order of magnitude in under 5 minutes, and explain the full path of an HTTP request from browser to database and back without notes.

Day folders in this phase:

- [Day 1](day-001-latency-numbers-orders-of-magnitude/README.md) - Latency numbers, orders of magnitude
- [Day 2](day-002-back-of-envelope-qps-storage-bandwidth/README.md) - Back-of-envelope: QPS, storage, bandwidth
- [Day 3](day-003-estimation-ii-peak-vs-average-growth-modeling/README.md) - Estimation II: peak vs average, growth modeling
- [Day 4](day-004-tcp-internals-handshake-congestion-control-nagle/README.md) - TCP internals: handshake, congestion control, Nagle
- [Day 5](day-005-udp-quic-when-to-abandon-tcp/README.md) - UDP, QUIC, when to abandon TCP
- [Day 6](day-006-tls-handshake-session-resumption-mtls-cert-chains/README.md) - TLS: handshake, session resumption, mTLS, cert chains
- [Day 7](day-007-http11-http2-http3/README.md) - HTTP/1.1 -> HTTP/2 -> HTTP/3
- [Day 8](day-008-dns-deep-dive-resolution-ttl-anycast-geodns/README.md) - DNS deep dive: resolution, TTL, anycast, GeoDNS
- [Day 9](day-009-cdn-architecture-pops-origin-shield-cache-keys/README.md) - CDN architecture: PoPs, origin shield, cache keys
- [Day 10](day-010-load-balancing-l4-vs-l7-algorithms-health-checks/README.md) - Load balancing L4 vs L7, algorithms, health checks
- [Day 11](day-011-reverse-proxies-api-gateways-service-mesh-basics/README.md) - Reverse proxies, API gateways, service mesh basics
- [Day 12](day-012-rest-design-resources-idempotency-status-codes/README.md) - REST design: resources, idempotency, status codes
- [Day 13](day-013-grpc-protobuf-streaming-rpc-schema-evolution/README.md) - gRPC, protobuf, streaming RPC, schema evolution
- [Day 14](day-014-graphql-resolvers-n1-persisted-queries-federation/README.md) - GraphQL: resolvers, N+1, persisted queries, federation
- [Day 15](day-015-api-versioning-deprecation-backward-compatibility/README.md) - API versioning, deprecation, backward compatibility
- [Day 16](day-016-caching-strategies-aside-through-behind-refresh-ahead/README.md) - Caching strategies: aside, through, behind, refresh-ahead
- [Day 17](day-017-eviction-lru-lfu-arc-w-tinylfu-ttl-design/README.md) - Eviction: LRU, LFU, ARC, W-TinyLFU; TTL design
- [Day 18](day-018-cache-failure-modes-stampede-hot-key-penetration/README.md) - Cache failure modes: stampede, hot key, penetration
- [Day 19](day-019-redis-internals-data-structures-memory-model-persistence/README.md) - [STAR] Redis internals: data structures, memory model, persistence
- [Day 20](day-020-redis-cluster-sentinel-streams-lua-scripting/README.md) - [STAR] Redis Cluster, Sentinel, Streams, Lua scripting
- [Day 21](day-021-multi-tier-caching-browser-cdn-app-db/README.md) - Multi-tier caching: browser -> CDN -> app -> DB
- [Day 22](day-022-relational-internals-storage-layout-mvcc-vacuum/README.md) - [STAR] Relational internals: storage layout, MVCC, vacuum
- [Day 23](day-023-isolation-levels-phantom-reads-ssi-lock-escalation/README.md) - Isolation levels, phantom reads, SSI, lock escalation
- [Day 24](day-024-indexing-b-tree-gin-gist-brin-partial-covering/README.md) - [STAR] Indexing: B-tree, GIN, GiST, BRIN, partial, covering
- [Day 25](day-025-url-shortener/README.md) - [MOCK #1] URL Shortener