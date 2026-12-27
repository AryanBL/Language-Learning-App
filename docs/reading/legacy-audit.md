# Reading runtime audit

The learner API creates a pinned Reading snapshot through assessment service and diagnostics, then assigns and scores the bank modules through the Reading router and phase code. The worker enters through inventory (foreground) or prefetch (background). Both use bank generation. Pending reviews enter through the worker and resume in the bank. Both bank paths write acceptance through the same approval function.

| Dependency | Pre-change behavior | Removal strategy |
| --- | --- | --- |
| Skill loader, skill assets, allocation | Historical skill selection, two blueprint branches, two allocation algorithms | Load the current weighted definition directly and use its block allocator for generation, pairing and recovery |
| Configuration, router, policy, storage | Historical snapshot dispatch, staged deliveries and adaptive challenge phases | Pin the weighted snapshot and keep only the current learner flow. Clean Reading rows and obsolete tables through a forward migration |
| Bank, assembly, validation, scope | Historical wire schema branches, review fallback citations, review reuse after refinement | Use current wire contracts, demand independent evidence and solve the complete revised candidate |
| Provider resolution | Shared text defaults can supply missing Reading routes | Require explicit generation, review and refinement route selections |
| Worker recovery | Pending candidate provenance is retained after known review failures | Persist the frozen candidate before review, and chronicle attempts, responses and recovery durably |
| Diagnostics, benchmarks and fixtures | Historical executable variants and reports coexist with current workflows | Retain historical reports as archive material and test the active contract with offline fixtures |
