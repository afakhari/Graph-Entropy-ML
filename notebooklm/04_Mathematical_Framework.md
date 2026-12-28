# Mathematical framework — notation locked to E36

Display equations in LTR, unchanged. Graph simple, undirected, unweighted. G=(V,E), n=|V|, m=|E|, A adjacency, d_v degree, W=2m. D(G)=max_{u,v} dist_G(u,v); rho(G)=max_i |lambda_i(A)|=lambda_max(A). Density=2m/[n(n−1)] for n>1.

$$p_v=d_v/W,\quad H_1(G)=-\sum_{v\in V}p_v\log_2p_v.$$

$$H_2(G;\mathcal P)=\sum_{C\in\mathcal P}\left[\frac{b_C}{W}\log_2\frac{W}{W_C}+\sum_{v\in C}\frac{d_v}{W}\log_2\frac{W_C}{d_v}\right].$$

W_C=sum degrees in C; b_C=number of crossing edges incident to C. P is a fixed greedy modularity partition, not optimized H2. Zero-volume terms omitted; zero-entropy convention for W=0.

$$H_1-H_2=\sum_C\frac{W_C-b_C}{W}\log_2\frac{W}{W_C},\quad 0\le H_2\le H_1\le\log_2n.$$

$$e_1=H_1/\log_2n,\quad e_2=H_2/\log_2n,\quad e_3=(H_1-H_2)/H_1.$$

For e1>0, e3=1−e2/e1; no new independent information. Zero denominators assigned zero in implementation.

$$s_v=\frac{d_v}{W}\log_2\frac{W_C}{d_v}+\frac{b_v}{W}\log_2\frac{W}{W_C},\qquad\sum_v s_v=H_2(G;\mathcal P).$$

b_v is external degree of v. Not a Shapley value or predictive entropy. For coverage choose communities with smallest absolute labeled count among those with eligible nodes, then uniformly sample eligible vertices (community coverage) or maximize s_v (structural coverage).

$$\mathrm{MAE}=\frac1N\sum_i|y_i-\hat y_i|,\quad R^2=1-\frac{\sum_i(y_i-\hat y_i)^2}{\sum_i(y_i-\bar y)^2}.$$

$$\operatorname{AULC}(M)=\frac1{20}\sum_{t=1}^{20}\frac{M_{t-1}+M_t}{2}.$$

Macro-F1 is unweighted mean of class F1. AULC uses all 21 measurements including step 0; shown in percent. Differences of percentages are percentage points.

$$H(Y)=-\sum_c q_c\log_2q_c,\qquad H_{pred}(v)=-\sum_c\hat p_{vc}\log\hat p_{vc}.$$

$$h=\Pr(Y_u=Y_v),\quad h_{adj}=\frac{h-\sum_c\pi_c^2}{1-\sum_c\pi_c^2},\quad LI=\frac{I(Y_u;Y_v)}{H(Y_u)}.$$

LI uses endpoint labels of a uniformly sampled oriented edge and is undefined when denominator zero. Label entropy bits; homophily and LI dimensionless. Signed deletion entropy baseline uses natural logarithms. Do not mix these notions.
