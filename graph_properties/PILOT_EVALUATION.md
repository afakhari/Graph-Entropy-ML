# Additional evaluation of existing 1000 graphs
Source: artifact 17902056381, run 51922341129. ZIP CRC checked in current session. No new graph generation. Python sklearn RF 60 trees, min_samples_leaf=2, random_state=42, n_jobs=2. Base n,m,degree_std,degree_max,clustering; entropy adds h1,h2. Fixed split train_test_split(test_size=.2,random_state=42,stratify=family). Size split retained n<=80 vs >80. Results MAE/R2:
|split|target|features|train|test|MAE|R2|
|---|---|---|---:|---:|---:|---:|
|fixed|diameter|base|800|200|1.263512|.911499|
|fixed|diameter|entropy|800|200|1.155904|.924834|
|fixed|spectral_radius|base|800|200|.335588|.988331|
|fixed|spectral_radius|entropy|800|200|.339465|.988240|
|size|diameter|base|752|248|1.216407|.925717|
|size|diameter|entropy|752|248|1.332034|.916033|
|size|spectral_radius|base|752|248|1.239387|.904028|
|size|spectral_radius|entropy|752|248|1.226012|.902603|
Learning curve on same fixed 200 test graphs: train.sample(k,random_state=42), entropy RF diameter MAE 120:1.676799, 400:1.370962, 800:1.140721. Full sample reordered relative to fixed split so RF result differs slightly. NetworkX approximation.diameter(g,seed=42) on same test graphs: MAE .165, wall time .079593 s including graph6 decode on current runtime. No comparable feature-inclusive RF timing yet; no speedup claim. Fixed and size splits exploratory, not final untouched tests. No isomorphism grouping. ECHO official loader normalizes diameter by 40; separate dataset license not verified, no ECHO run. 
