# selib provenance
Upstream: https://github.com/SuuTTT/selib
MIT, Copyright (c) 2026 SuuTTT.
Copied verbatim from main tree 68ab285711e473bedc6a9e1e54013fb156927aff:
- LICENSE blob 43f5af7cf28bb4845e1536e6503b3893a7712b3b
- selib/metrics.py blob ea9377deaef7948410d4609e925435efaed6a115
Both destination blobs verified identical. Only structural_entropy_2d is used as an independent numerical reference, not a new acquisition strategy. The upstream module supports weights; our experiments use simple unweighted graphs. No extra runtime dependencies beyond existing NumPy, NetworkX and scikit-learn. The library is not itself a substitute for the peer-reviewed Li and Pan (2016) definition. No claim that its optimizer or published benchmarks were reproduced.
