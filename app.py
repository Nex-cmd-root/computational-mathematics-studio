import io
import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
from PIL import Image

st.set_page_config(
    page_title="Computational Mathematics Studio",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

PALETTE = {
    "primary": "#2563EB",
    "secondary": "#0D9488",
    "accent": "#E11D48",
    "amber": "#D97706",
    "purple": "#7C3AED",
    "slate": "#475569",
    "dark": "#0F172A",
    "grid": "rgba(148, 163, 184, 0.25)",
    "zero": "rgba(71, 85, 105, 0.55)",
}


def style_figure(fig, title, x_title="x", y_title="y", height=480, equal_aspect=False, x_range=None, y_range=None, hovermode="closest"):
    xaxis_cfg = dict(
        title=x_title,
        showgrid=True,
        gridcolor=PALETTE["grid"],
        zeroline=True,
        zerolinecolor=PALETTE["zero"],
        zerolinewidth=1.5,
    )
    yaxis_cfg = dict(
        title=y_title,
        showgrid=True,
        gridcolor=PALETTE["grid"],
        zeroline=True,
        zerolinecolor=PALETTE["zero"],
        zerolinewidth=1.5,
    )
    if x_range is not None:
        xaxis_cfg["range"] = x_range
    if y_range is not None:
        yaxis_cfg["range"] = y_range
    if equal_aspect:
        yaxis_cfg["scaleanchor"] = "x"
        yaxis_cfg["scaleratio"] = 1

    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color=PALETTE["dark"])),
        xaxis=xaxis_cfg,
        yaxis=yaxis_cfg,
        template="plotly_white",
        height=height,
        hovermode=hovermode,
        font=dict(family="Inter, Segoe UI, sans-serif", size=12, color=PALETTE["dark"]),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1.0,
            bgcolor="rgba(255,255,255,0.8)",
        ),
        margin=dict(l=55, r=30, t=80, b=50),
    )
    return fig


def format_complex_num(val):
    real_p = float(np.real(val))
    imag_p = float(np.imag(val))
    if abs(imag_p) < 1e-6:
        return f"{real_p:.2f}"
    elif abs(real_p) < 1e-6:
        return f"{imag_p:+.2f}i"
    else:
        return f"{real_p:.2f} {imag_p:+.2f}i"


def generate_matrix_image(matrix, title="Matrix Visualization", colormap="Blues"):
    fig, ax = plt.subplots(figsize=(6.2, 5.2), dpi=220)
    cax = ax.matshow(matrix, cmap=colormap, alpha=0.92)
    m, n = matrix.shape
    vmin, vmax = float(np.min(matrix)), float(np.max(matrix))
    span = vmax - vmin if vmax > vmin else 1.0
    cmap_obj = plt.get_cmap(colormap)

    for i in range(m):
        for j in range(n):
            val = matrix[i, j]
            val_str = f"{val:.2f}" if abs(val - round(val)) > 1e-4 else f"{int(round(val))}"
            norm_v = (val - vmin) / span
            r, g, b, _ = cmap_obj(norm_v)
            luminance = 0.299 * r + 0.587 * g + 0.114 * b
            txt_color = "#FFFFFF" if luminance < 0.52 else "#0F172A"
            ax.text(j, i, val_str, ha="center", va="center", color=txt_color, fontsize=13, weight="bold")

    ax.set_xticks(range(n))
    ax.set_yticks(range(m))
    ax.set_xticklabels([f"Col {j+1}" for j in range(n)], fontsize=10, color="#1E293B")
    ax.set_yticklabels([f"Row {i+1}" for i in range(m)], fontsize=10, color="#1E293B")
    ax.set_xticks(np.arange(-0.5, n, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, m, 1), minor=True)
    ax.grid(which="minor", color="#FFFFFF", linestyle="-", linewidth=1.8)
    ax.tick_params(which="minor", bottom=False, left=False, top=False)
    for spine in ax.spines.values():
        spine.set_edgecolor("#CBD5E1")
        spine.set_linewidth(1.2)

    cbar = fig.colorbar(cax, ax=ax, fraction=0.046, pad=0.04)
    cbar.outline.set_edgecolor("#CBD5E1")
    ax.set_title(title, fontsize=14, pad=20, weight="bold", color="#0F172A")
    plt.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return buf.getvalue()


st.sidebar.title("📐 Math Studio")
st.sidebar.caption("Interactive Computational Mathematics")

selected_module = st.sidebar.selectbox(
    "Choose a Module:",
    [
        "🏠 Home & Overview",
        "📐 Module 1: Conic Sections & Nonlinear Systems",
        "🎯 Module 2: Limits, Continuity & Discontinuities",
        "📈 Module 3: Derivatives, Tangents & Optimization",
        "📊 Module 4: Integration & Computing Applications",
        "⛰️ Module 5: Multivariable Calculus & Gradient Descent",
        "🔄 Module 6: Differential Equations (ODEs) & Oscillations",
        "🔲 Module 7: Linear Algebra & Matrix Transformations",
        "📐 Module 8: Orthogonality, Projections & Least Squares",
        "🌟 Module 9: Eigenvalues, Diagonalization & SVD"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    """
    **Topics Covered:**
    - Analytic Geometry & Calculus
    - Differential Equations & Dynamics
    - Linear Algebra, Projections & SVD
    - Applied domains: Machine Learning, Robotics, Computer Vision, Signal Processing.
    """
)


if selected_module == "🏠 Home & Overview":
    st.title("📐 Computational Mathematics Studio")
    st.markdown(
        """
        Welcome to **Computational Mathematics Studio**, an open interactive web application 
        that bridges mathematical theory, graphical intuition, and real-world applications in 
        **Computer Science, Data Science, Engineering, and Machine Learning**.
        """
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("### 📐 Geometry & Algebra\n- Conic Sections (Foci & Directrices)\n- Linear & Nonlinear Systems\n- Vector Spaces & Subspaces")
    with col2:
        st.success("### 📈 Calculus in Action\n- Limits & Asymptotes\n- Instantaneous Rates & Tangents\n- Definite Integrals & Accumulation")
    with col3:
        st.warning("### 🤖 Applied Computing\n- Partial Derivatives & Gradient Descent\n- ODEs in Robotics & Systems\n- Matrix SVD & Image Compression")

    st.markdown("---")
    st.subheader("💡 Key Capabilities")
    st.markdown(
        r"""
        - **Interactive Visualizers:** Real-time sliders for curves, tangents, vector spaces, and 3D surfaces.
        - **Geometric Highlighters:** Toggle foci, directrices, latus rectum, and $PF = PP'$ geometric equality proofs.
        - **Step-by-Step Solvers:** Built-in calculators in every module to compute and verify solutions.
        - **Matrix Image Export:** Custom matrix builder ($2\times 2$, $3\times 3$, $4\times 4$) with 1-click high-resolution PNG export.
        - **SVD Image & Data Compression:** Upload custom images or test synthetic patterns to explore low-rank matrix approximation.
        - **Reference Formulas & Worked Examples:** Essential definitions, worked exercises, and reference links in every module.
        """
    )


elif selected_module == "📐 Module 1: Conic Sections & Nonlinear Systems":
    st.header("Module 1: Conic Sections & Nonlinear Systems")
    st.markdown(
        "A **conic section** is formed by the intersection of a plane and a right circular cone: "
        "circles, parabolas, ellipses, and hyperbolas."
    )

    u1_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Conic & System Calculator"], horizontal=True)

    if u1_mode == "Interactive Visualizer":
        conic_type = st.selectbox(
            "Select Conic Type:",
            ["Parabola ((x-h)² = 4p(y-k))", "Ellipse ((x-h)²/a² + (y-k)²/b² = 1)", "Hyperbola ((x-h)²/a² - (y-k)²/b² = 1)", "Nonlinear System Intersection"]
        )

        if "Parabola" in conic_type:
            st.subheader("Parabola: Focus, Vertex & Directrix")
            st.markdown(
                "**Definition:** A parabola is the set of all points $P$ equidistant from a fixed point $F$ (focus) "
                "and a fixed line $d$ (directrix): $PF = PP'$."
            )

            col_p1, col_p2 = st.columns([1, 2])
            with col_p1:
                p_val = st.slider("Focal parameter p:", -3.0, 3.0, 1.0, 0.2)
                h = st.slider("Vertex X (h):", -4.0, 4.0, 0.0, 0.5)
                k = st.slider("Vertex Y (k):", -4.0, 4.0, 0.0, 0.5)

                st.markdown("### 🔍 Highlight Feature")
                hl_feature = st.multiselect(
                    "Highlight on graph:",
                    ["Focus Point (F)", "Directrix Line (d)", "Vertex (V)", "Latus Rectum (4|p|)", "Prove Definition (PF = PP')"],
                    default=["Focus Point (F)", "Directrix Line (d)", "Vertex (V)"]
                )

                if p_val != 0:
                    focus_y = k + p_val
                    directrix_y = k - p_val
                    st.write(f"**Vertex $V$:** `({h:.2f}, {k:.2f})`")
                    st.write(f"**Focus $F$:** `({h:.2f}, {focus_y:.2f})`")
                    st.write(f"**Directrix line:** `y = {directrix_y:.2f}`")
                    st.write(f"**Latus Rectum Length:** `4|p| = {abs(4*p_val):.2f}`")

            with col_p2:
                if p_val == 0:
                    st.warning("When p = 0, the parabola degenerates.")
                else:
                    x_vals = np.linspace(-8, 8, 500)
                    y_vals = ((x_vals - h) ** 2) / (4 * p_val) + k

                    fig = go.Figure()
                    fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode="lines", name="Parabola", line=dict(color=PALETTE["primary"], width=3)))

                    if "Directrix Line (d)" in hl_feature:
                        fig.add_trace(go.Scatter(x=[-8, 8], y=[directrix_y, directrix_y], mode="lines", name=f"Directrix (y = {directrix_y:.2f})", line=dict(color=PALETTE["purple"], dash="dash", width=2.5)))

                    if "Focus Point (F)" in hl_feature:
                        fig.add_trace(go.Scatter(x=[h], y=[focus_y], mode="markers+text", name="Focus F", text=[f"  F({h:.1f}, {focus_y:.1f})"], textposition="top right", marker=dict(color="#F59E0B", size=14, symbol="star", line=dict(color=PALETTE["dark"], width=1))))

                    if "Vertex (V)" in hl_feature:
                        fig.add_trace(go.Scatter(x=[h], y=[k], mode="markers+text", name="Vertex V", text=[f"  V({h:.1f}, {k:.1f})"], textposition="bottom right", marker=dict(color=PALETTE["secondary"], size=11, symbol="circle", line=dict(color="white", width=1.5))))

                    if "Latus Rectum (4|p|)" in hl_feature:
                        lr_x0, lr_x1 = h - 2 * abs(p_val), h + 2 * abs(p_val)
                        fig.add_trace(go.Scatter(x=[lr_x0, lr_x1], y=[focus_y, focus_y], mode="lines+markers", name="Latus Rectum", line=dict(color=PALETTE["amber"], width=3.5)))

                    if "Prove Definition (PF = PP')" in hl_feature:
                        p_x = h + 2 * p_val
                        p_y = ((p_x - h) ** 2) / (4 * p_val) + k
                        dist_pf = np.sqrt((p_x - h) ** 2 + (p_y - focus_y) ** 2)
                        dist_pp = abs(p_y - directrix_y)
                        fig.add_trace(go.Scatter(x=[h, p_x], y=[focus_y, p_y], mode="lines+markers", name=f"PF = {dist_pf:.2f}", line=dict(color=PALETTE["accent"], width=2.5)))
                        fig.add_trace(go.Scatter(x=[p_x, p_x], y=[p_y, directrix_y], mode="lines+markers", name=f"PP' = {dist_pp:.2f}", line=dict(color=PALETTE["accent"], dash="dot", width=2.5)))
                        fig.add_annotation(x=p_x, y=p_y, text=f"P({p_x:.1f}, {p_y:.1f})<br>PF = PP' = {dist_pf:.2f}", showarrow=True, arrowhead=2, bgcolor="rgba(255,255,255,0.9)", bordercolor=PALETTE["accent"])

                    style_figure(fig, "Interactive Parabola with Geometric Features", height=520, equal_aspect=True, x_range=[-8, 8], y_range=[-8, 8])
                    st.plotly_chart(fig, use_container_width=True)

        elif "Ellipse" in conic_type:
            st.subheader("Ellipse: Dual Foci & Axes")
            col_e1, col_e2 = st.columns([1, 2])
            with col_e1:
                a_axis = st.slider("Semi-axis a (horizontal):", 0.5, 6.0, 4.0, 0.5)
                b_axis = st.slider("Semi-axis b (vertical):", 0.5, 6.0, 2.5, 0.5)
                h_e = st.slider("Center X (h):", -3.0, 3.0, 0.0, 0.5)
                k_e = st.slider("Center Y (k):", -3.0, 3.0, 0.0, 0.5)

                if a_axis >= b_axis:
                    c_dist = np.sqrt(a_axis ** 2 - b_axis ** 2)
                    f1 = (h_e - c_dist, k_e)
                    f2 = (h_e + c_dist, k_e)
                else:
                    c_dist = np.sqrt(b_axis ** 2 - a_axis ** 2)
                    f1 = (h_e, k_e - c_dist)
                    f2 = (h_e, k_e + c_dist)

                ecc = c_dist / max(a_axis, b_axis)
                st.write(f"**Center:** `({h_e:.2f}, {k_e:.2f})`")
                st.write(f"**Focal Distance c:** `{c_dist:.2f}`")
                st.write(f"**Eccentricity e:** `{ecc:.3f}`")
                st.write(f"**Focus 1:** `({f1[0]:.2f}, {f1[1]:.2f})`")
                st.write(f"**Focus 2:** `({f2[0]:.2f}, {f2[1]:.2f})`")
                st.write(f"**Sum of Distances 2a:** `{2 * max(a_axis, b_axis):.2f}`")

            with col_e2:
                theta = np.linspace(0, 2 * np.pi, 300)
                x_ell = h_e + a_axis * np.cos(theta)
                y_ell = k_e + b_axis * np.sin(theta)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_ell, y=y_ell, mode="lines", fill="toself", fillcolor="rgba(13, 148, 136, 0.08)", name="Ellipse", line=dict(color=PALETTE["secondary"], width=3)))
                fig.add_trace(go.Scatter(x=[h_e - a_axis, h_e + a_axis], y=[k_e, k_e], mode="lines", name="Horizontal Axis", line=dict(color=PALETTE["slate"], dash="dot", width=1.5)))
                fig.add_trace(go.Scatter(x=[h_e, h_e], y=[k_e - b_axis, k_e + b_axis], mode="lines", name="Vertical Axis", line=dict(color=PALETTE["slate"], dash="dot", width=1.5)))
                fig.add_trace(go.Scatter(x=[h_e], y=[k_e], mode="markers", name="Center (h,k)", marker=dict(color=PALETTE["dark"], size=8)))
                fig.add_trace(go.Scatter(x=[f1[0], f2[0]], y=[f1[1], f2[1]], mode="markers+text", text=[" F1", " F2"], textposition="top right", name="Foci", marker=dict(color="#F59E0B", size=13, symbol="star", line=dict(color=PALETTE["dark"], width=1))))

                style_figure(fig, "Ellipse Geometry", height=520, equal_aspect=True, x_range=[-8, 8], y_range=[-8, 8])
                st.plotly_chart(fig, use_container_width=True)

        elif "Hyperbola" in conic_type:
            st.subheader("Hyperbola: Branches & Asymptotes")
            col_h1, col_h2 = st.columns([1, 2])
            with col_h1:
                a_hyp = st.slider("Semi-transverse axis (a):", 0.5, 4.0, 2.0, 0.5)
                b_hyp = st.slider("Semi-conjugate axis (b):", 0.5, 4.0, 1.5, 0.5)
                c_hyp = np.sqrt(a_hyp ** 2 + b_hyp ** 2)
                st.write(f"**Vertices:** `(±{a_hyp:.2f}, 0)`")
                st.write(f"**Foci:** `(±{c_hyp:.2f}, 0)`")
                st.write(f"**Eccentricity e:** `{c_hyp / a_hyp:.3f}`")
                st.write(f"**Asymptotes:** `y = ±{b_hyp / a_hyp:.2f}x`")

            with col_h2:
                t = np.linspace(-2.2, 2.2, 300)
                x_r = a_hyp * np.cosh(t)
                y_r = b_hyp * np.sinh(t)
                x_l = -a_hyp * np.cosh(t)
                y_l = b_hyp * np.sinh(t)

                x_asymp = np.linspace(-8, 8, 100)
                y_asymp_pos = (b_hyp / a_hyp) * x_asymp
                y_asymp_neg = -(b_hyp / a_hyp) * x_asymp

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_r, y=y_r, mode="lines", name="Hyperbola Branches", line=dict(color=PALETTE["purple"], width=3)))
                fig.add_trace(go.Scatter(x=x_l, y=y_l, mode="lines", showlegend=False, line=dict(color=PALETTE["purple"], width=3)))
                fig.add_trace(go.Scatter(x=x_asymp, y=y_asymp_pos, mode="lines", name="Asymptotes", line=dict(color=PALETTE["amber"], dash="dash", width=2)))
                fig.add_trace(go.Scatter(x=x_asymp, y=y_asymp_neg, mode="lines", showlegend=False, line=dict(color=PALETTE["amber"], dash="dash", width=2)))
                fig.add_trace(go.Scatter(x=[-a_hyp, a_hyp], y=[0, 0], mode="markers", name="Vertices", marker=dict(color=PALETTE["secondary"], size=10)))
                fig.add_trace(go.Scatter(x=[-c_hyp, c_hyp], y=[0, 0], mode="markers", name="Foci", marker=dict(color=PALETTE["accent"], size=12, symbol="star")))

                style_figure(fig, "Hyperbola with Asymptotes and Foci", height=520, equal_aspect=True, x_range=[-8, 8], y_range=[-8, 8])
                st.plotly_chart(fig, use_container_width=True)

        else:
            st.subheader("Solving Nonlinear Systems Graphically")
            st.latex(r"\begin{cases} x^2 + y^2 = 13 \\ 3x + 2y = 0 \end{cases}")
            theta = np.linspace(0, 2 * np.pi, 300)
            r = np.sqrt(13)
            x_circle = r * np.cos(theta)
            y_circle = r * np.sin(theta)
            x_line = np.linspace(-5, 5, 100)
            y_line = -1.5 * x_line

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_circle, y=y_circle, mode="lines", fill="toself", fillcolor="rgba(37, 99, 235, 0.08)", name="Circle: x² + y² = 13", line=dict(color=PALETTE["primary"], width=3)))
            fig.add_trace(go.Scatter(x=x_line, y=y_line, mode="lines", name="Line: 3x + 2y = 0", line=dict(color=PALETTE["secondary"], width=2.5)))
            fig.add_trace(go.Scatter(x=[2, -2], y=[-3, 3], mode="markers+text", name="Intersections", text=["  (2, -3)", "  (-2, 3)"], textposition="top right", marker=dict(color=PALETTE["accent"], size=12, line=dict(color="white", width=1.5))))
            style_figure(fig, "Circle & Line Intersection", height=480, equal_aspect=True, x_range=[-5.5, 5.5], y_range=[-5.5, 5.5])
            st.plotly_chart(fig, use_container_width=True)

    else:
        st.subheader("🧮 Conic & System Calculator")
        calc_choice = st.selectbox("Choose Problem to Solve:", ["Solve Parabola Features from Equation", "Solve Circle-Line System Intersections"])

        if calc_choice == "Solve Parabola Features from Equation":
            st.markdown("Enter standard form parameters: $(x - h)^2 = 4p(y - k)$ or $(y - k)^2 = 4p(x - h)$")
            c_p_type = st.radio("Axis Orientation:", ["Vertical Axis (x-h)² = 4p(y-k)", "Horizontal Axis (y-k)² = 4p(x-h)"], horizontal=True)
            col_in1, col_in2, col_in3 = st.columns(3)
            with col_in1:
                h_in = st.number_input("h (Vertex X):", value=0.0, step=0.5)
            with col_in2:
                k_in = st.number_input("k (Vertex Y):", value=0.0, step=0.5)
            with col_in3:
                four_p = st.number_input("4p coefficient:", value=8.0, step=1.0)

            if four_p != 0:
                p_calc = four_p / 4.0
                st.markdown("#### 📝 Step-by-Step Solution:")
                st.write(f"1. **Focal Length $p$:** $p = \\frac{{{four_p}}}{{4}} = {p_calc:.4f}$")
                if "Vertical" in c_p_type:
                    f_pt = (h_in, k_in + p_calc)
                    d_eq = f"y = {k_in - p_calc:.4f}"
                    sym_axis = f"x = {h_in:.4f}"
                    direction = "Upward" if p_calc > 0 else "Downward"
                else:
                    f_pt = (h_in + p_calc, k_in)
                    d_eq = f"x = {h_in - p_calc:.4f}"
                    sym_axis = f"y = {k_in:.4f}"
                    direction = "Right" if p_calc > 0 else "Left"

                st.write(f"2. **Vertex $V$:** `({h_in:.4f}, {k_in:.4f})`")
                st.write(f"3. **Focus $F$:** `({f_pt[0]:.4f}, {f_pt[1]:.4f})`")
                st.write(f"4. **Directrix Line:** `{d_eq}`")
                st.write(f"5. **Axis of Symmetry:** `{sym_axis}`")
                st.write(f"6. **Opening Direction:** **{direction}**")
                st.write(f"7. **Latus Rectum Length:** `$4|p| = {abs(four_p):.4f}$`")

        else:
            st.markdown("Solve the system: $\\begin{cases} x^2 + y^2 = R^2 \\\\ Ax + By = C \\end{cases}$")
            col_s1, col_s2, col_s3, col_s4 = st.columns(4)
            with col_s1:
                r_sq = st.number_input("R² (radius squared):", value=13.0, step=1.0)
            with col_s2:
                a_coef = st.number_input("A (line coeff x):", value=3.0, step=1.0)
            with col_s3:
                b_coef = st.number_input("B (line coeff y):", value=2.0, step=1.0)
            with col_s4:
                c_coef = st.number_input("C (line constant):", value=0.0, step=1.0)

            if b_coef != 0:
                qa = a_coef ** 2 + b_coef ** 2
                qb = -2 * a_coef * c_coef
                qc = c_coef ** 2 - (b_coef ** 2) * r_sq
                disc_quad = qb ** 2 - 4 * qa * qc
                st.markdown("#### 📝 Step-by-Step Algebraic Elimination:")
                st.write(f"1. Express $y$ in terms of $x$: $y = \\frac{{{c_coef} - ({a_coef})x}}{{{b_coef}}}$")
                st.write(f"2. Substitute into circle: $({qa})x^2 + ({qb})x + ({qc}) = 0$")
                st.write(f"3. Discriminant $\\Delta = b^2 - 4ac = {disc_quad:.4f}$")
                if disc_quad > 0:
                    x1 = (-qb + np.sqrt(disc_quad)) / (2 * qa)
                    x2 = (-qb - np.sqrt(disc_quad)) / (2 * qa)
                    y1 = (c_coef - a_coef * x1) / b_coef
                    y2 = (c_coef - a_coef * x2) / b_coef
                    st.success(f"Two Real Intersections found:\n- **P1:** `({x1:.3f}, {y1:.3f})`\n- **P2:** `({x2:.3f}, {y2:.3f})`")
                elif abs(disc_quad) < 1e-6:
                    x_t = -qb / (2 * qa)
                    y_t = (c_coef - a_coef * x_t) / b_coef
                    st.info(f"Line is tangent to the circle at single point: `({x_t:.3f}, {y_t:.3f})`")
                else:
                    st.error("Discriminant is negative. No real intersection points (the line does not cross the circle).")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        st.markdown(
            r"""
            **Standard Conic Equations:**
            - **Circle:** $(x - h)^2 + (y - k)^2 = r^2$
            - **Parabola (Vertical):** $(x - h)^2 = 4p(y - k)$, Focus $(h, k+p)$, Directrix $y = k - p$.
            - **Parabola (Horizontal):** $(y - k)^2 = 4p(x - h)$, Focus $(h+p, k)$, Directrix $x = h - p$.
            - **Ellipse (Horizontal Major):** $\frac{(x-h)^2}{a^2} + \frac{(y-k)^2}{b^2} = 1$, where $c^2 = a^2 - b^2$.
            """
        )
    with col_f2:
        st.markdown(
            r"""
            **Hyperbola & Geometric Terms:**
            - **Hyperbola:** $\frac{(x-h)^2}{a^2} - \frac{(y-k)^2}{b^2} = 1$, where $c^2 = a^2 + b^2$, Asymptotes $y = \pm \frac{b}{a}(x-h) + k$.
            - **Focus:** The fixed reference point(s) defining the locus.
            - **Directrix:** The fixed guiding line perpendicular to the axis of symmetry.
            - **Latus Rectum:** Line segment through focus parallel to directrix; length is $4|p|$.
            """
        )

    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Find the focus and directrix of the parabola x² = -8y"):
        st.write("**Solution:** Standard form is $x^2 = 4py$. Here $4p = -8 \\implies p = -2$. Vertex is $(0, 0)$. Focus is $(0, p) = (0, -2)$. Directrix is $y = -p \\implies y = 2$.")
    with st.expander("Example 2: Find the vertices, minor axis endpoints, and foci of 4x² + 9y² = 36"):
        st.write("**Solution:** Divide by 36: $\\frac{x^2}{9} + \\frac{y^2}{4} = 1$. Hence $a^2=9 \\implies a=3$, $b^2=4 \\implies b=2$. Vertices are $(\\pm 3, 0)$. Minor endpoints are $(0, \\pm 2)$. $c = \\sqrt{a^2 - b^2} = \\sqrt{5}$, so foci are $(\\pm \\sqrt{5}, 0)$.")

    st.markdown(
        """
        **🔗 References:**
        - Kaufmann & Schwitters (2003), *Algebra for College Students*, Chapter 8: Conic Sections.
        - [Khan Academy: Conic Sections Guide](https://www.khanacademy.org/math/algebra2/x2ec2f6f830c9fb89:conics)
        """
    )


elif selected_module == "🎯 Module 2: Limits, Continuity & Discontinuities":
    st.header("Module 2: Limits, Continuity & Discontinuities")
    st.markdown(
        "A **limit** describes the value that a function approaches as $x$ gets arbitrarily close to $a$: "
        "$\\lim_{x \\to a} f(x) = L$."
    )

    u2_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Limits & Continuity Calculator"], horizontal=True)

    if u2_mode == "Interactive Visualizer":
        limit_tab1, limit_tab2, limit_tab3 = st.tabs([
            "Left/Right Approximations",
            "Types of Discontinuities",
            "The Squeeze Theorem"
        ])

        with limit_tab1:
            target = st.number_input("Target x-value (a):", value=2.0, step=0.5)
            delta = st.slider("Closeness step (Δx):", 0.001, 1.0, 0.2, 0.01)

            def f_sample(x):
                return x ** 2 - x + 2

            steps = np.array([delta * 4, delta * 2, delta * 1, delta * 0.2, delta * 0.01])
            left_x = target - steps
            right_x = target + steps
            limit_y = f_sample(target)

            c_t, c_p = st.columns([1, 1])
            with c_t:
                st.write("**Numerical Left-Hand Limit:**")
                for lx in left_x:
                    st.code(f"x = {lx:7.4f}  =>  f(x) = {f_sample(lx):7.4f}")
                st.write("**Numerical Right-Hand Limit:**")
                for rx in right_x:
                    st.code(f"x = {rx:7.4f}  =>  f(x) = {f_sample(rx):7.4f}")

            with c_p:
                x_d = np.linspace(target - 3, target + 3, 300)
                y_d = f_sample(x_d)
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_d, y=y_d, mode="lines", name="f(x) = x² - x + 2", line=dict(color=PALETTE["primary"], width=3)))
                fig.add_trace(go.Scatter(x=left_x, y=f_sample(left_x), mode="markers", name="Left approach", marker=dict(color=PALETTE["amber"], size=9)))
                fig.add_trace(go.Scatter(x=right_x, y=f_sample(right_x), mode="markers", name="Right approach", marker=dict(color=PALETTE["secondary"], size=9)))
                fig.add_trace(go.Scatter(x=[target], y=[limit_y], mode="markers", name=f"Limit ({target:.1f}, {limit_y:.2f})", marker=dict(color=PALETTE["accent"], size=12, symbol="diamond")))
                fig.add_vline(x=target, line_dash="dot", line_color=PALETTE["slate"], opacity=0.5)
                fig.add_hline(y=limit_y, line_dash="dot", line_color=PALETTE["slate"], opacity=0.5)
                style_figure(fig, f"Approaching x = {target}", x_title="x", y_title="f(x)", height=430)
                st.plotly_chart(fig, use_container_width=True)

        with limit_tab2:
            disc_type = st.radio("Select Discontinuity Type:", ["Removable Discontinuity (Hole)", "Jump Discontinuity (Step)", "Infinite Discontinuity (Asymptote)"], horizontal=True)
            if "Removable" in disc_type:
                st.latex(r"f(x) = \frac{x^2 - 1}{x - 1}, \quad a = 1")
                xv = np.linspace(-1, 3, 300)
                xv = xv[xv != 1.0]
                yv = (xv ** 2 - 1) / (xv - 1)
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=xv, y=yv, mode="lines", name="f(x)", line=dict(color=PALETTE["primary"], width=3)))
                fig.add_trace(go.Scatter(x=[1], y=[2], mode="markers", name="Hole at (1, 2)", marker=dict(color="white", size=13, line=dict(color=PALETTE["accent"], width=3))))
                style_figure(fig, "Removable Discontinuity (Point Hole)", x_title="x", y_title="f(x)", height=430)
                st.plotly_chart(fig, use_container_width=True)
            elif "Jump" in disc_type:
                st.latex(r"f(x) = \begin{cases} 1, & x < 0 \\ 2, & x \ge 0 \end{cases}")
                x_l = np.linspace(-3, -0.01, 150)
                x_r = np.linspace(0.0, 3, 150)
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_l, y=np.ones_like(x_l), mode="lines", name="x < 0", line=dict(color=PALETTE["accent"], width=3)))
                fig.add_trace(go.Scatter(x=[0], y=[1], mode="markers", name="Open circle (0, 1)", marker=dict(color="white", size=11, line=dict(color=PALETTE["accent"], width=2.5))))
                fig.add_trace(go.Scatter(x=x_r, y=np.ones_like(x_r) * 2, mode="lines", name="x ≥ 0", line=dict(color=PALETTE["secondary"], width=3)))
                fig.add_trace(go.Scatter(x=[0], y=[2], mode="markers", name="Solid circle (0, 2)", marker=dict(color=PALETTE["secondary"], size=11)))
                style_figure(fig, "Jump Discontinuity", x_title="x", y_title="f(x)", height=430, y_range=[0, 3])
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.latex(r"f(x) = \frac{1}{x - 3}")
                x1 = np.linspace(0, 2.93, 200)
                x2 = np.linspace(3.07, 6, 200)
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x1, y=1 / (x1 - 3), mode="lines", name="Left branch", line=dict(color=PALETTE["purple"], width=3)))
                fig.add_trace(go.Scatter(x=x2, y=1 / (x2 - 3), mode="lines", name="Right branch", line=dict(color=PALETTE["purple"], width=3)))
                fig.add_trace(go.Scatter(x=[3, 3], y=[-20, 20], mode="lines", name="Vertical Asymptote (x = 3)", line=dict(color=PALETTE["accent"], dash="dash", width=2)))
                style_figure(fig, "Infinite Discontinuity at x = 3", x_title="x", y_title="f(x)", height=430, y_range=[-15, 15])
                st.plotly_chart(fig, use_container_width=True)

        with limit_tab3:
            st.subheader("The Squeeze Theorem: x² sin(1/x)")
            x_sq = np.linspace(-0.5, 0.5, 1000)
            x_sq = x_sq[x_sq != 0]
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_sq, y=x_sq ** 2, mode="lines", name="Upper Bound: +x²", line=dict(color=PALETTE["slate"], dash="dash", width=2)))
            fig.add_trace(go.Scatter(x=x_sq, y=-(x_sq ** 2), mode="lines", fill="tonexty", fillcolor="rgba(148, 163, 184, 0.16)", name="Lower Bound: -x²", line=dict(color=PALETTE["slate"], dash="dash", width=2)))
            fig.add_trace(go.Scatter(x=x_sq, y=(x_sq ** 2) * np.sin(1 / x_sq), mode="lines", name="g(x) = x² sin(1/x)", line=dict(color=PALETTE["secondary"], width=2.2)))
            fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", name="Limit (0, 0)", marker=dict(color=PALETTE["accent"], size=10)))
            style_figure(fig, "Squeeze Theorem Envelope at the Origin", x_title="x", y_title="y", height=430)
            st.plotly_chart(fig, use_container_width=True)

    else:
        st.subheader("🧮 Limit & Continuity Checker")
        st.markdown("Evaluate rational functions $\\frac{N(x)}{D(x)}$ and test continuity conditions at $x = a$.")
        col_l1, col_l2 = st.columns(2)
        with col_l1:
            poly_type = st.selectbox("Select Function Form:", ["Rational: (x² - c)/(x - a)", "Polynomial: x² + c", "Reciprocal: 1/(x - a)"])
            eval_a = st.number_input("Point a:", value=2.0, step=0.5)
        with col_l2:
            param_c = st.number_input("Parameter c:", value=4.0, step=1.0)

        st.markdown("#### 📝 Evaluation & Continuity Diagnosis:")
        if "Rational" in poly_type:
            num = eval_a ** 2 - param_c
            st.write(f"Direct Substitution at $x = {eval_a}$: $\\frac{{{eval_a}^2 - {param_c}}}{{{eval_a} - {eval_a}}} = \\frac{{{num}}}{{0}}$")
            if abs(eval_a ** 2 - param_c) < 1e-5:
                factored_limit = 2 * eval_a
                st.success(f"Indeterminate Form 0/0! Factoring gives $\\frac{{(x - {eval_a})(x + {eval_a})}}{{x - {eval_a}}} = x + {eval_a}$.\n\n"
                           f"- **Limit Value:** $\\lim_{{x \\to {eval_a}}} f(x) = {factored_limit:.4f}$\n"
                           f"- **Continuity:** Discontinuous at $x = {eval_a}$ (**Removable Discontinuity / Hole**).")
            else:
                st.error(f"Non-zero over zero: Vertical Asymptote! **Infinite Discontinuity** at $x = {eval_a}$.")
        elif "Polynomial" in poly_type:
            val_p = eval_a ** 2 + param_c
            st.success(f"Polynomials are continuous everywhere!\n- $f({eval_a}) = {val_p:.4f}$\n- $\\lim_{{x \\to {eval_a}}} f(x) = {val_p:.4f}$\n- **Function is Continuous at $x = {eval_a}$**.")
        else:
            st.error(f"Denominator is 0 at $x = {eval_a}$. $\\lim_{{x \\to {eval_a}^-}} = -\\infty$, $\\lim_{{x \\to {eval_a}^+}} = +\\infty$. **Infinite Discontinuity**.")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Continuity at a Point:** $f(x)$ is continuous at $x = a$ iff: (1) $f(a)$ is defined, (2) $\lim_{x \to a} f(x)$ exists, and (3) $\lim_{x \to a} f(x) = f(a)$.
        - **Limit Laws:** $\lim [f(x) \pm g(x)] = L \pm M$, $\lim [f(x)g(x)] = LM$, $\lim [f(x)/g(x)] = L/M$ (for $M \ne 0$).
        - **Squeeze Theorem:** If $f(x) \le g(x) \le h(x)$ near $a$ and $\lim f(x) = \lim h(x) = L$, then $\lim g(x) = L$.
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Evaluate lim (x² - 4)/(x - 2) as x → 2"):
        st.write("Factor $(x-2)(x+2)/(x-2) = x+2$. Substitute $x = 2$: $2 + 2 = 4$.")
    with st.expander("Example 2: Prove that lim |x|/x as x → 0 does not exist"):
        st.write("Left-hand limit: for $x < 0$, $|x|/x = -x/x = -1$. Right-hand limit: for $x > 0$, $|x|/x = +1$. Since $-1 \\neq +1$, the two-sided limit does not exist (Jump Discontinuity).")
    st.markdown("🔗 **References:** Stewart (2023), *Calculus*, Chapter 2: Limits and Continuity.")


elif selected_module == "📈 Module 3: Derivatives, Tangents & Optimization":
    st.header("Module 3: Derivatives, Tangents & Optimization")
    st.markdown("The derivative $f'(a)$ is the instantaneous rate of change and the slope of the tangent line at $(a, f(a))$.")

    u3_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Derivative & Tangent Calculator"], horizontal=True)

    if u3_mode == "Interactive Visualizer":
        calc_view = st.selectbox(
            "Select Demonstration:",
            ["Secant Lines Approaching Tangent (First Principles)", "Tangents & Orthogonal Normals", "Turning Points & Extrema (2nd Derivative Test)", "Kinematics: Position, Velocity & Acceleration"]
        )

        if "First Principles" in calc_view:
            col_d1, col_d2 = st.columns([1, 2])
            with col_d1:
                a_pt = st.slider("Evaluation point a:", -2.0, 2.0, 1.0, 0.1)
                h_val = st.slider("Step size h (watch h → 0):", 0.02, 2.0, 1.0, 0.05)
                f_a = a_pt ** 2 - a_pt + 1
                f_ah = (a_pt + h_val) ** 2 - (a_pt + h_val) + 1
                secant_slope = (f_ah - f_a) / h_val
                tangent_slope = 2 * a_pt - 1
                st.metric("Secant Slope m_sec", f"{secant_slope:.4f}")
                st.metric("Tangent Slope f'(a)", f"{tangent_slope:.4f}")
                st.write(f"**Difference |m_sec - f'(a)|:** `{abs(secant_slope - tangent_slope):.4f}`")

            with col_d2:
                x_d = np.linspace(-3, 4, 300)
                y_d = x_d ** 2 - x_d + 1
                y_sec = secant_slope * (x_d - a_pt) + f_a
                y_tan = tangent_slope * (x_d - a_pt) + f_a

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_d, y=y_d, mode="lines", name="f(x) = x² - x + 1", line=dict(color=PALETTE["primary"], width=3)))
                fig.add_trace(go.Scatter(x=x_d, y=y_sec, mode="lines", name="Secant Line", line=dict(color=PALETTE["amber"], dash="dot", width=2.5)))
                fig.add_trace(go.Scatter(x=x_d, y=y_tan, mode="lines", name="Tangent Line", line=dict(color=PALETTE["secondary"], dash="dash", width=2.5)))
                fig.add_trace(go.Scatter(x=[a_pt, a_pt + h_val], y=[f_a, f_ah], mode="markers+text", text=["  P(a, f(a))", "  Q(a+h, f(a+h))"], textposition="top left", name="Points P & Q", marker=dict(color=PALETTE["accent"], size=10)))
                style_figure(fig, "Limiting Position of Secant Line as h → 0", x_title="x", y_title="y", height=480, y_range=[-3, 14])
                st.plotly_chart(fig, use_container_width=True)

        elif "Tangents & Orthogonal" in calc_view:
            x_t = st.slider("Point x₁:", -2.5, 2.5, 1.0, 0.1)
            y_t = x_t ** 3 - 3 * x_t
            m_tan = 3 * x_t ** 2 - 3
            m_norm = -1 / m_tan if abs(m_tan) > 1e-4 else None

            x_d = np.linspace(-3.5, 3.5, 300)
            y_d = x_d ** 3 - 3 * x_d
            y_tan = m_tan * (x_d - x_t) + y_t

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_d, y=y_d, mode="lines", name="f(x) = x³ - 3x", line=dict(color=PALETTE["primary"], width=3)))
            fig.add_trace(go.Scatter(x=x_d, y=y_tan, mode="lines", name=f"Tangent (m={m_tan:.2f})", line=dict(color=PALETTE["secondary"], width=2.5)))
            if m_norm is not None:
                y_norm = m_norm * (x_d - x_t) + y_t
                fig.add_trace(go.Scatter(x=x_d, y=y_norm, mode="lines", name=f"Normal (m={m_norm:.2f})", line=dict(color=PALETTE["accent"], dash="dash", width=2.5)))
            else:
                fig.add_trace(go.Scatter(x=[x_t, x_t], y=[-6, 6], mode="lines", name="Normal (vertical)", line=dict(color=PALETTE["accent"], dash="dash", width=2.5)))
            fig.add_trace(go.Scatter(x=[x_t], y=[y_t], mode="markers", name="P(x₁, y₁)", marker=dict(color=PALETTE["dark"], size=11, line=dict(color="white", width=1.5))))
            style_figure(fig, "Tangent and Orthogonal Normal Line (1:1 Aspect Ratio)", x_title="x", y_title="y", height=500, equal_aspect=True, x_range=[-4.5, 4.5], y_range=[-5.5, 5.5])
            st.plotly_chart(fig, use_container_width=True)

        elif "Turning Points" in calc_view:
            st.latex(r"f(x) = 2x^3 - 3x^2 - 12x + 5 \implies f'(x) = 6(x-2)(x+1)")
            x_pts = np.linspace(-3, 4, 300)
            y_f = 2 * (x_pts ** 3) - 3 * (x_pts ** 2) - 12 * x_pts + 5
            y_fp = 6 * (x_pts ** 2) - 6 * x_pts - 12

            fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.12, subplot_titles=["Function f(x) with Extrema", "Derivative f'(x) Crossing Zero"])
            fig.add_trace(go.Scatter(x=x_pts, y=y_f, mode="lines", name="f(x)", line=dict(color=PALETTE["primary"], width=3)), row=1, col=1)
            fig.add_trace(go.Scatter(x=[-1], y=[12], mode="markers+text", name="Local Max", text=["Local Max (-1, 12)"], textposition="top center", marker=dict(color=PALETTE["accent"], size=11)), row=1, col=1)
            fig.add_trace(go.Scatter(x=[2], y=[-15], mode="markers+text", name="Local Min", text=["Local Min (2, -15)"], textposition="bottom center", marker=dict(color=PALETTE["secondary"], size=11)), row=1, col=1)
            fig.add_trace(go.Scatter(x=x_pts, y=y_fp, mode="lines", name="f'(x)", line=dict(color=PALETTE["amber"], width=2.5)), row=2, col=1)
            fig.add_trace(go.Scatter(x=[-1, 2], y=[0, 0], mode="markers", name="f'(x) = 0", marker=dict(color=PALETTE["dark"], size=9)), row=2, col=1)
            fig.add_hline(y=0, line_dash="dot", line_color=PALETTE["slate"], row=2, col=1)
            fig.update_layout(template="plotly_white", height=540, font=dict(family="Inter, Segoe UI, sans-serif", size=12), legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="right", x=1.0), margin=dict(l=55, r=30, t=80, b=50))
            st.plotly_chart(fig, use_container_width=True)

        else:
            t_time = np.linspace(0, 5, 250)
            s_pos = t_time ** 3 - 6 * t_time ** 2 + 9 * t_time
            v_vel = 3 * t_time ** 2 - 12 * t_time + 9
            a_acc = 6 * t_time - 12

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=t_time, y=s_pos, mode="lines", name="Position s(t)", line=dict(color=PALETTE["primary"], width=3)))
            fig.add_trace(go.Scatter(x=t_time, y=v_vel, mode="lines", name="Velocity v(t) = s'(t)", line=dict(color=PALETTE["secondary"], width=2.5)))
            fig.add_trace(go.Scatter(x=t_time, y=a_acc, mode="lines", name="Acceleration a(t) = v'(t)", line=dict(color=PALETTE["accent"], dash="dash", width=2.5)))
            fig.add_trace(go.Scatter(x=[1, 3], y=[0, 0], mode="markers", name="Rest (v = 0)", marker=dict(color=PALETTE["dark"], size=11, symbol="x")))
            style_figure(fig, "Kinematics Motion Curves (Rest at t = 1s and t = 3s)", x_title="Time t (s)", y_title="Value", height=460, hovermode="x unified")
            st.plotly_chart(fig, use_container_width=True)

    else:
        st.subheader("🧮 Derivative & Tangent Calculator")
        st.markdown("Analyze any cubic polynomial: $f(x) = A x^3 + B x^2 + C x + D$ at point $x = x_0$.")
        col_c1, col_c2, col_c3, col_c4, col_c5 = st.columns(5)
        with col_c1:
            a_c = st.number_input("A (x³):", value=1.0, step=0.5)
        with col_c2:
            b_c = st.number_input("B (x²):", value=-3.0, step=0.5)
        with col_c3:
            c_c = st.number_input("C (x):", value=0.0, step=0.5)
        with col_c4:
            d_c = st.number_input("D (const):", value=2.0, step=0.5)
        with col_c5:
            x0_in = st.number_input("Evaluation x₀:", value=2.0, step=0.5)

        f_val = a_c * (x0_in ** 3) + b_c * (x0_in ** 2) + c_c * x0_in + d_c
        fp_val = 3 * a_c * (x0_in ** 2) + 2 * b_c * x0_in + c_c
        fpp_val = 6 * a_c * x0_in + 2 * b_c

        st.markdown("#### 📝 Step-by-Step Derivative Results:")
        st.write(f"1. **Function Value:** $f({x0_in}) = {f_val:.4f}$")
        st.write(f"2. **First Derivative (Slope):** $f'({x0_in}) = 3({a_c})({x0_in})^2 + 2({b_c})({x0_in}) + {c_c} = {fp_val:.4f}$")
        st.write(f"3. **Second Derivative (Concavity):** $f''({x0_in}) = 6({a_c})({x0_in}) + 2({b_c}) = {fpp_val:.4f}$")
        t_intercept = f_val - fp_val * x0_in
        st.success(f"**Tangent Line Equation:** $y = {fp_val:.4f}x {'+' if t_intercept >= 0 else '-'} {abs(t_intercept):.4f}$")
        if abs(fp_val) > 1e-4:
            m_norm = -1.0 / fp_val
            n_intercept = f_val - m_norm * x0_in
            st.info(f"**Normal Line Equation:** $y = {m_norm:.4f}x {'+' if n_intercept >= 0 else '-'} {abs(n_intercept):.4f}$")
        else:
            st.info(f"**Normal Line Equation:** Vertical line $x = {x0_in}$")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        st.markdown(
            r"""
            - **First Principles Definition:** $f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}$
            - **Power Rule:** $\frac{d}{dx}[x^n] = n x^{n-1}$
            - **Product Rule:** $(uv)' = u'v + uv'$
            - **Quotient Rule:** $\left(\frac{u}{v}\right)' = \frac{vu' - uv'}{v^2}$
            """
        )
    with col_f2:
        st.markdown(
            r"""
            - **Chain Rule:** $\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$
            - **Tangent Line:** $y - y_1 = m(x - x_1)$ where $m = f'(x_1)$
            - **Normal Line:** Slope $m_n = -1/m$ (perpendicular to tangent)
            - **Optimization:** Turning points occur where $f'(x) = 0$. $f''(x) > 0 \implies$ Local Min; $f''(x) < 0 \implies$ Local Max.
            """
        )

    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Find the tangent to y = x² at the point P(1, 1)"):
        st.write("Derivative $f'(x) = 2x$. At $x = 1$, slope $m = 2(1) = 2$. Tangent line: $y - 1 = 2(x - 1) \\implies y = 2x - 1$.")
    with st.expander("Example 2: A ball drops from 450m. When does it hit the ground and at what velocity? (s(t) = 450 - 4.9t²)"):
        st.write("Set $s(t) = 0 \\implies 4.9t^2 = 450 \\implies t = \\sqrt{450/4.9} \\approx 9.58$ seconds. Velocity $v(t) = s'(t) = -9.8t \\implies v(9.58) = -93.9$ m/s.")
    st.markdown("🔗 **References:** Stewart (2023), *Calculus*, Chapter 3: Differentiation Rules.")


elif selected_module == "📊 Module 4: Integration & Computing Applications":
    st.header("Module 4: Integration & Computing Applications")
    st.markdown("Integration answers: *'Given the rate of change, what was the accumulated quantity?'*")

    u4_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Definite Integral & Accumulation Calculator"], horizontal=True)

    if u4_mode == "Interactive Visualizer":
        int_choice = st.selectbox(
            "Select Integration Demonstration:",
            ["Riemann Sums & Definite Integral", "Signed Net Area", "Server Data Buffer Accumulation", "Continuous Probability Density (PDF)"]
        )

        if "Riemann Sums" in int_choice:
            col_r1, col_r2 = st.columns([1, 2])
            with col_r1:
                n_rect = st.slider("Number of Rectangles (n):", 2, 80, 10, 2)
                r_method = st.selectbox("Rule:", ["Left Endpoint", "Right Endpoint", "Midpoint"])
                a_int, b_int = 0.0, 3.0
                exact_area = (b_int ** 3 / 3 + b_int) - (a_int ** 3 / 3 + a_int)

                dx = (b_int - a_int) / n_rect
                x_centers = np.linspace(a_int + dx / 2, b_int - dx / 2, n_rect)
                if r_method == "Left Endpoint":
                    x_eval = np.linspace(a_int, b_int - dx, n_rect)
                elif r_method == "Right Endpoint":
                    x_eval = np.linspace(a_int + dx, b_int, n_rect)
                else:
                    x_eval = x_centers

                y_eval = x_eval ** 2 + 1
                approx_area = float(np.sum(y_eval * dx))
                st.metric("Approximate Riemann Area", f"{approx_area:.4f}")
                st.metric("Exact Analytical Integral", f"{exact_area:.4f}")
                st.write(f"**Approximation Error:** `{abs(approx_area - exact_area):.4f}`")

            with col_r2:
                x_c = np.linspace(a_int - 0.4, b_int + 0.4, 300)
                y_c = x_c ** 2 + 1
                fig = go.Figure()
                fig.add_trace(go.Bar(x=x_centers, y=y_eval, width=dx * 0.98, name="Riemann Rectangles", marker=dict(color="rgba(37, 99, 235, 0.28)", line=dict(color=PALETTE["primary"], width=1.4))))
                fig.add_trace(go.Scatter(x=x_c, y=y_c, mode="lines", name="f(x) = x² + 1", line=dict(color=PALETTE["dark"], width=3)))
                fig.add_trace(go.Scatter(x=x_eval, y=y_eval, mode="markers", name="Sample Points", marker=dict(color=PALETTE["accent"], size=6)))
                style_figure(fig, f"Riemann Rectangles ({r_method}, n = {n_rect})", x_title="x", y_title="f(x)", height=470)
                st.plotly_chart(fig, use_container_width=True)

        elif "Signed Net Area" in int_choice:
            x_sign = np.linspace(0, 2 * np.pi, 300)
            fig = go.Figure()
            x_pos = np.linspace(0, np.pi, 150)
            x_neg = np.linspace(np.pi, 2 * np.pi, 150)
            fig.add_trace(go.Scatter(x=x_pos, y=np.sin(x_pos), fill="tozeroy", fillcolor="rgba(13, 148, 136, 0.28)", mode="lines", name="Positive Area (+2.0)", line=dict(color=PALETTE["secondary"], width=2)))
            fig.add_trace(go.Scatter(x=x_neg, y=np.sin(x_neg), fill="tozeroy", fillcolor="rgba(225, 29, 72, 0.28)", mode="lines", name="Negative Area (-2.0)", line=dict(color=PALETTE["accent"], width=2)))
            fig.add_trace(go.Scatter(x=x_sign, y=np.sin(x_sign), mode="lines", name="f(x) = sin(x)", line=dict(color=PALETTE["dark"], width=2.5)))
            style_figure(fig, "∫₀²ᵖᶦ sin(x) dx = (+2.0) + (-2.0) = 0 Net Signed Area", x_title="x (radians)", y_title="sin(x)", height=440)
            st.plotly_chart(fig, use_container_width=True)

        elif "Buffer Accumulation" in int_choice:
            t_max = st.slider("Time window t (seconds):", 1.0, 10.0, float(np.pi), 0.2)
            t_arr = np.linspace(0, t_max, 300)
            r_in = 100 + 30 * np.sin(t_arr)
            r_out = 80 + 20 * np.cos(t_arr)
            dt = t_arr[1] - t_arr[0]
            accum = np.cumsum(r_in - r_out) * dt

            fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.12, subplot_titles=["Traffic Rates (MB/s)", "Net Buffer Volume (MB)"])
            fig.add_trace(go.Scatter(x=t_arr, y=r_in, mode="lines", name="Incoming R₁(t)", line=dict(color=PALETTE["primary"], width=2.5)), row=1, col=1)
            fig.add_trace(go.Scatter(x=t_arr, y=r_out, mode="lines", name="Outgoing R₂(t)", line=dict(color=PALETTE["amber"], width=2.5)), row=1, col=1)
            fig.add_trace(go.Scatter(x=t_arr, y=accum, mode="lines", fill="tozeroy", fillcolor="rgba(13, 148, 136, 0.2)", name="Net Buffer", line=dict(color=PALETTE["secondary"], width=3)), row=2, col=1)
            fig.update_layout(template="plotly_white", height=500, hovermode="x unified", font=dict(family="Inter, Segoe UI, sans-serif", size=12), legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="right", x=1.0), margin=dict(l=55, r=30, t=80, b=50))
            st.plotly_chart(fig, use_container_width=True)
            st.metric("Total Data Accumulated in Buffer", f"{accum[-1]:.2f} MB")

        else:
            col_pb1, col_pb2 = st.columns([1, 2])
            with col_pb1:
                a_p = st.slider("Lower bound a:", 0.0, 1.0, 0.2, 0.05)
                b_p = st.slider("Upper bound b:", 0.0, 1.0, 0.8, 0.05)
                if a_p > b_p:
                    a_p, b_p = b_p, a_p
                prob = b_p ** 2 - a_p ** 2
                st.metric(f"P({a_p:.2f} ≤ X ≤ {b_p:.2f})", f"{prob:.4f}")
                st.metric("Expected Value E[X] = ∫₀¹ x(2x) dx", "0.6667")
            with col_pb2:
                x_pdf = np.linspace(0, 1, 200)
                x_fill = np.linspace(a_p, b_p, 100)
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=x_pdf, y=2 * x_pdf, mode="lines", name="PDF f(x) = 2x", line=dict(color=PALETTE["dark"], width=3)))
                fig.add_trace(go.Scatter(x=x_fill, y=2 * x_fill, fill="tozeroy", fillcolor="rgba(13, 148, 136, 0.35)", mode="lines", name=f"P({a_p:.2f} ≤ X ≤ {b_p:.2f})", line=dict(color=PALETTE["secondary"], width=2)))
                style_figure(fig, "Continuous Probability Density Function", x_title="x", y_title="f(x)", height=440)
                st.plotly_chart(fig, use_container_width=True)

    else:
        st.subheader("🧮 Definite Integral & Rate Accumulation Calculator")
        st.markdown("Accumulate rate function: $R(t) = a t^2 + b t + c$ over interval $[t_1, t_2]$.")
        col_i1, col_i2, col_i3, col_i4, col_i5 = st.columns(5)
        with col_i1:
            ai = st.number_input("a (t²):", value=0.0, step=0.1)
        with col_i2:
            bi = st.number_input("b (t):", value=0.5, step=0.1)
        with col_i3:
            ci = st.number_input("c (const):", value=20.0, step=1.0)
        with col_i4:
            t1_in = st.number_input("Lower limit t₁:", value=0.0, step=1.0)
        with col_i5:
            t2_in = st.number_input("Upper limit t₂:", value=30.0, step=1.0)

        def anti(t):
            return (ai / 3.0) * (t ** 3) + (bi / 2.0) * (t ** 2) + ci * t

        total_accum = anti(t2_in) - anti(t1_in)
        avg_rate = total_accum / (t2_in - t1_in) if t2_in != t1_in else ci

        st.markdown("#### 📝 Step-by-Step Integration Solution:")
        st.write(f"1. **Indefinite Antiderivative:** $\\int ({ai}t^2 + {bi}t + {ci}) dt = \\frac{{{ai}}}{{3}}t^3 + \\frac{{{bi}}}{{2}}t^2 + {ci}t + C$")
        st.write(f"2. **Evaluate at Upper Bound $t_2 = {t2_in}$:** $F({t2_in}) = {anti(t2_in):.4f}$")
        st.write(f"3. **Evaluate at Lower Bound $t_1 = {t1_in}$:** $F({t1_in}) = {anti(t1_in):.4f}$")
        st.success(f"**Total Accumulated Quantity:** $\\int_{{{t1_in}}}^{{{t2_in}}} R(t) dt = {total_accum:.4f}$ (e.g., Megabytes or Joules)")
        st.info(f"**Average Rate of Change over Interval:** `{avg_rate:.4f}` units/second")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Fundamental Theorem of Calculus (FTC):** $\int_a^b f(x) dx = F(b) - F(a)$ where $F'(x) = f(x)$.
        - **Power Rule for Integrals:** $\int x^n dx = \frac{x^{n+1}}{n+1} + C \quad (n \ne -1)$.
        - **Integration by Parts:** $\int u dv = uv - \int v du$ (LIATE preference: Logarithmic, Inverse trig, Algebraic, Trig, Exponential).
        - **Computing Accumulation:** $\text{Total Data} = \int R(t) dt$, $\text{Energy} = \int P(t) dt$, $\text{Signal Energy} = \int |x(t)|^2 dt$.
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Server transmits data at R(t) = 120 + 15t MB/s. Total data in first 10 seconds?"):
        st.write("$\\int_0^{10} (120 + 15t) dt = [120t + 7.5t^2]_0^{10} = 120(10) + 7.5(100) = 1200 + 750 = 1950$ MB.")
    with st.expander("Example 2: Evaluate ∫ x e^x dx using integration by parts"):
        st.write("Let $u = x, dv = e^x dx \\implies du = dx, v = e^x$. $\\int x e^x dx = x e^x - \\int e^x dx = x e^x - e^x + C = e^x(x - 1) + C$.")
    st.markdown("🔗 **References:** Stewart (2023), *Calculus*, Chapters 5 & 6: Applications of Definite Integrals.")


elif selected_module == "⛰️ Module 5: Multivariable Calculus & Gradient Descent":
    st.header("Module 5: Multivariable Calculus & Gradient Descent")
    st.markdown("The **gradient vector** $\\nabla f$ points toward steepest ascent; **gradient descent** steps in the direction $-\\nabla f$ to minimize loss in optimization and AI.")

    u5_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Multivariable & Gradient Descent Calculator"], horizontal=True)

    if u5_mode == "Interactive Visualizer":
        mv_type = st.selectbox("Select Visual View:", ["3D Surface & Partial Derivatives", "Interactive 2D Contour Gradient Descent Simulator"])
        if "3D Surface" in mv_type:
            col_m1, col_m2 = st.columns([1, 2])
            with col_m1:
                surf_type = st.selectbox("Surface:", ["Paraboloid: z = x² + y²", "Saddle: z = x² - y²"])
                x_p0 = st.slider("x₀:", -2.0, 2.0, 1.0, 0.2)
                y_p0 = st.slider("y₀:", -2.0, 2.0, 1.0, 0.2)
                df_x = 2 * x_p0
                df_y = 2 * y_p0 if "Paraboloid" in surf_type else -2 * y_p0
                st.write(f"**∂z/∂x (slope in x):** `{df_x:.2f}`")
                st.write(f"**∂z/∂y (slope in y):** `{df_y:.2f}`")
                st.metric("||∇z|| Magnitude", f"{np.sqrt(df_x ** 2 + df_y ** 2):.2f}")
            with col_m2:
                g_vals = np.linspace(-3, 3, 50)
                X, Y = np.meshgrid(g_vals, g_vals)
                Z = X ** 2 + Y ** 2 if "Paraboloid" in surf_type else X ** 2 - Y ** 2
                z_pt = x_p0 ** 2 + y_p0 ** 2 if "Paraboloid" in surf_type else x_p0 ** 2 - y_p0 ** 2
                fig = go.Figure(data=[go.Surface(
                    z=Z, x=X, y=Y, colorscale="Viridis", opacity=0.88,
                    contours_z=dict(show=True, usecolormap=True, highlightcolor="white", project_z=True)
                )])
                fig.add_trace(go.Scatter3d(x=[x_p0], y=[y_p0], z=[z_pt], mode="markers", name="P(x₀, y₀, z₀)", marker=dict(color=PALETTE["accent"], size=8, line=dict(color="white", width=2))))
                fig.update_layout(
                    title=dict(text="3D Surface with Evaluation Point & Z-Contours", font=dict(size=16, color=PALETTE["dark"])),
                    scene=dict(xaxis_title="x", yaxis_title="y", zaxis_title="z"),
                    template="plotly_white",
                    height=520,
                    margin=dict(l=20, r=20, t=60, b=20),
                )
                st.plotly_chart(fig, use_container_width=True)
        else:
            col_gd1, col_gd2 = st.columns([1, 2])
            with col_gd1:
                lr = st.slider("Learning Rate (α):", 0.01, 1.1, 0.15, 0.02)
                steps = st.slider("Number of Steps:", 1, 30, 10, 1)
                wx = st.slider("Initial w₁:", -3.0, 3.0, 2.5, 0.5)
                wy = st.slider("Initial w₂:", -3.0, 3.0, 2.5, 0.5)

                hist_x, hist_y = [wx], [wy]
                cx, cy = wx, wy
                for _ in range(steps):
                    gx, gy = 2 * cx, 4 * cy
                    cx -= lr * gx
                    cy -= lr * gy
                    hist_x.append(cx)
                    hist_y.append(cy)

                loss = cx ** 2 + 2 * (cy ** 2)
                st.metric("Final Loss L(w₁, w₂)", f"{loss:.6f}")
                if loss > 50:
                    st.error("Divergence! Learning rate too high.")
                elif loss < 1e-3:
                    st.success("Converged to optimum at (0, 0)!")
            with col_gd2:
                gw = np.linspace(-3.5, 3.5, 120)
                W1, W2 = np.meshgrid(gw, gw)
                Loss_grid = W1 ** 2 + 2 * (W2 ** 2)
                fig = go.Figure()
                fig.add_trace(go.Contour(x=gw, y=gw, z=Loss_grid, colorscale="Blues", contours=dict(showlabels=True, labelfont=dict(size=10, color=PALETTE["dark"])), opacity=0.85))
                fig.add_trace(go.Scatter(x=hist_x, y=hist_y, mode="lines+markers", name="Descent Path", marker=dict(color=PALETTE["accent"], size=7, line=dict(color="white", width=1)), line=dict(color=PALETTE["amber"], width=3)))
                fig.add_trace(go.Scatter(x=[wx], y=[wy], mode="markers", name="Start", marker=dict(color=PALETTE["dark"], size=10, symbol="circle")))
                fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", name="Minimum (0, 0)", marker=dict(color="#10B981", size=14, symbol="star", line=dict(color=PALETTE["dark"], width=1))))
                style_figure(fig, "Gradient Descent Trajectory on Loss Surface", x_title="w₁", y_title="w₂", height=500, equal_aspect=True, x_range=[-3.5, 3.5], y_range=[-3.5, 3.5])
                st.plotly_chart(fig, use_container_width=True)

    else:
        st.subheader("🧮 Multivariable Gradient & Descent Calculator")
        st.markdown("Analyze loss function: $L(w_1, w_2) = A w_1^2 + B w_2^2 + C w_1 w_2$.")
        col_g1, col_g2, col_g3 = st.columns(3)
        with col_g1:
            ag = st.number_input("A (w₁²):", value=1.0, step=0.5)
        with col_g2:
            bg = st.number_input("B (w₂²):", value=2.0, step=0.5)
        with col_g3:
            cg = st.number_input("C (w₁w₂):", value=0.0, step=0.5)

        col_w1, col_w2, col_w3 = st.columns(3)
        with col_w1:
            w1_curr = st.number_input("Current w₁:", value=2.0, step=0.5)
        with col_w2:
            w2_curr = st.number_input("Current w₂:", value=1.0, step=0.5)
        with col_w3:
            alpha_lr = st.number_input("Learning rate α:", value=0.1, step=0.05)

        g_w1 = 2 * ag * w1_curr + cg * w2_curr
        g_w2 = 2 * bg * w2_curr + cg * w1_curr
        w1_new = w1_curr - alpha_lr * g_w1
        w2_new = w2_curr - alpha_lr * g_w2

        st.markdown("#### 📝 Step-by-Step Gradient Descent Update:")
        st.write(f"1. **Partial Derivative $\\frac{{\\partial L}}{{\\partial w_1}}$:** $2({ag})({w1_curr}) + ({cg})({w2_curr}) = {g_w1:.4f}$")
        st.write(f"2. **Partial Derivative $\\frac{{\\partial L}}{{\\partial w_2}}$:** $2({bg})({w2_curr}) + ({cg})({w1_curr}) = {g_w2:.4f}$")
        st.write(f"3. **Gradient Vector $\\nabla L$:** $\\begin{{bmatrix}} {g_w1:.4f} \\\\ {g_w2:.4f} \\end{{bmatrix}}$")
        st.success(f"**Updated Parameter Vector $\\theta_{{new}} = \\theta_{{old}} - \\alpha \\nabla L$:**\n\n"
                   f"- $w_{{1, new}} = {w1_curr} - ({alpha_lr})({g_w1:.4f}) = \\mathbf{{{w1_new:.4f}}}$\n"
                   f"- $w_{{2, new}} = {w2_curr} - ({alpha_lr})({g_w2:.4f}) = \\mathbf{{{w2_new:.4f}}}$")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Partial Derivative $\frac{\partial f}{\partial x}$:** Rate of change with respect to $x$ while holding all other variables constant.
        - **Clairaut's Theorem:** For smooth functions, mixed second partials are equal: $\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial^2 f}{\partial y \partial x}$.
        - **Gradient Vector:** $\nabla f = \begin{bmatrix} \partial f/\partial x_1 & \partial f/\partial x_2 & \dots & \partial f/\partial x_n \end{bmatrix}^T$. Points along steepest ascent.
        - **Gradient Descent Rule:** $\theta_{new} = \theta_{old} - \alpha \nabla L$ where $\alpha$ is the learning rate.
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Find all second-order partial derivatives of f(x, y) = x²y + y³"):
        st.write("First order: $f_x = 2xy$, $f_y = x^2 + 3y^2$. Second order: $f_{xx} = 2y$, $f_{yy} = 6y$, $f_{xy} = 2x$, $f_{yx} = 2x$ (Clairaut's theorem holds).")
    with st.expander("Example 2: Perform one gradient descent step for L(w1, w2) = w1² + 3w2² starting at (2, 1) with α = 0.1"):
        st.write("Gradient $\\nabla L = [2w_1, 6w_2]^T = [4, 6]^T$. New parameters: $w_1 = 2 - 0.1(4) = 1.6$, $w_2 = 1 - 0.1(6) = 0.4$.")
    st.markdown("🔗 **References:** Stewart (2023), *Calculus*, Chapter 14: Partial Derivatives; Magnus & Neudecker (2019), *Matrix Differential Calculus*.")


elif selected_module == "🔄 Module 6: Differential Equations (ODEs) & Oscillations":
    st.header("Module 6: Ordinary Differential Equations & Oscillations")
    st.markdown("Differential equations model dynamic physical, engineering, and computing systems across time.")

    u6_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 1st & 2nd Order ODE Calculator"], horizontal=True)

    if u6_mode == "Interactive Visualizer":
        ode_view = st.selectbox("Select Visual View:", ["1st Order: Family of Curves & Slope Field", "1st Order Model: Newton's Law of CPU Cooling", "2nd Order: Damped Oscillator in Robotics & Animation"])

        if "Family of Curves" in ode_view:
            x_vals = np.linspace(-3, 3, 250)
            c_constants = [-4, -2, 0, 2, 4]
            curve_colors = [PALETTE["purple"], PALETTE["primary"], PALETTE["secondary"], PALETTE["amber"], PALETTE["accent"]]
            fig = go.Figure()

            grid_x, grid_y = np.meshgrid(np.linspace(-3, 3, 13), np.linspace(-5, 9, 13))
            slopes = 2 * grid_x
            length = 0.18
            sf_x, sf_y = [], []
            for gx, gy, slp in zip(grid_x.flatten(), grid_y.flatten(), slopes.flatten()):
                dx_seg = length / np.sqrt(1 + slp ** 2)
                dy_seg = slp * dx_seg
                sf_x.extend([gx - dx_seg, gx + dx_seg, None])
                sf_y.extend([gy - dy_seg, gy + dy_seg, None])
            fig.add_trace(go.Scatter(x=sf_x, y=sf_y, mode="lines", name="Slope Field", line=dict(color="rgba(100, 116, 139, 0.35)", width=1.5), hoverinfo="skip"))

            for c, col in zip(c_constants, curve_colors):
                fig.add_trace(go.Scatter(x=x_vals, y=x_vals ** 2 + c, mode="lines", name=f"C = {c}", line=dict(color=col, width=2.5)))

            style_figure(fig, "Direction Field & Solution Family for dy/dx = 2x", x_title="x", y_title="y", height=480, y_range=[-5.5, 9.5])
            st.plotly_chart(fig, use_container_width=True)

        elif "CPU Cooling" in ode_view:
            col_c1, col_c2 = st.columns([1, 2])
            with col_c1:
                t_room = st.slider("Ambient Temp Ts (°C):", 15.0, 35.0, 25.0, 1.0)
                t_init = st.slider("Initial CPU Temp T₀ (°C):", 50.0, 105.0, 90.0, 5.0)
                k_cool = st.slider("Cooling Constant k:", 0.01, 0.2, 0.05, 0.01)
                t_half = np.log(2) / k_cool
                st.metric("Cooling Half-Life", f"{t_half:.1f} min")
            with col_c2:
                time_m = np.linspace(0, 60, 250)
                t_prof = t_room + (t_init - t_room) * np.exp(-k_cool * time_m)
                fig = go.Figure()
                fig.add_trace(go.Scatter(x=time_m, y=t_prof, mode="lines", fill="tozeroy", fillcolor="rgba(225, 29, 72, 0.1)", name="Processor Temp T(t)", line=dict(color=PALETTE["accent"], width=3)))
                fig.add_trace(go.Scatter(x=[0, 60], y=[t_room, t_room], mode="lines", name="Ambient Temp Ts", line=dict(color=PALETTE["secondary"], dash="dash", width=2)))
                style_figure(fig, "Newton's Law of Processor Cooling", x_title="Time (minutes)", y_title="Temperature (°C)", height=450, y_range=[0, 110], hovermode="x unified")
                st.plotly_chart(fig, use_container_width=True)

        else:
            col_os1, col_os2 = st.columns([1, 2])
            with col_os1:
                mass = 1.0
                k_sp = st.slider("Stiffness k:", 1.0, 20.0, 9.0, 1.0)
                c_damp = st.slider("Damping c:", 0.0, 12.0, 1.2, 0.2)
                disc = c_damp ** 2 - 4 * mass * k_sp
                st.write(f"**Discriminant $\\Delta = c^2 - 4mk$:** `{disc:.2f}`")
                if disc < -1e-4:
                    reg = "Underdamped (Oscillatory)"
                    st.warning(reg)
                elif abs(disc) <= 1e-4:
                    reg = "Critically Damped"
                    st.success(reg)
                else:
                    reg = "Overdamped (Sluggish)"
                    st.info(reg)

            with col_os2:
                t_span = np.linspace(0, 10, 500)
                if disc < -1e-4:
                    alpha = -c_damp / (2 * mass)
                    beta = np.sqrt(4 * mass * k_sp - c_damp ** 2) / (2 * mass)
                    y_disp = np.exp(alpha * t_span) * (np.cos(beta * t_span) - (alpha / beta) * np.sin(beta * t_span))
                elif abs(disc) <= 1e-4:
                    lam = -c_damp / (2 * mass)
                    y_disp = (1.0 - lam * t_span) * np.exp(lam * t_span)
                else:
                    r1 = (-c_damp + np.sqrt(disc)) / (2 * mass)
                    r2 = (-c_damp - np.sqrt(disc)) / (2 * mass)
                    c2 = -r1 / (r2 - r1)
                    c1 = 1.0 - c2
                    y_disp = c1 * np.exp(r1 * t_span) + c2 * np.exp(r2 * t_span)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=t_span, y=y_disp, mode="lines", name=reg, line=dict(color=PALETTE["amber"], width=3)))
                fig.add_trace(go.Scatter(x=[0, 10], y=[0, 0], mode="lines", name="Equilibrium", line=dict(color=PALETTE["slate"], dash="dash", width=1.5)))
                style_figure(fig, "Second-Order System Response y(t)", x_title="Time t (s)", y_title="Displacement y(t)", height=460, hovermode="x unified")
                st.plotly_chart(fig, use_container_width=True)

    else:
        st.subheader("🧮 ODE Classifier & Initial Value Problem Solver")
        ode_order = st.radio("ODE Order to Solve:", ["1st Order Linear: dy/dx + P y = Q", "2nd Order Homogeneous: a y'' + b y' + c y = 0"], horizontal=True)

        if "1st Order" in ode_order:
            st.markdown("Solve $dy/dx + P y = Q$ with initial condition $y(0) = y_0$.")
            col_od1, col_od2, col_od3 = st.columns(3)
            with col_od1:
                p_const = st.number_input("Constant P:", value=2.0, step=0.5)
            with col_od2:
                q_const = st.number_input("Constant Q:", value=6.0, step=0.5)
            with col_od3:
                y0_in = st.number_input("Initial Condition y(0):", value=1.0, step=0.5)

            st.markdown("#### 📝 Step-by-Step Integrating Factor Solution:")
            st.write(rf"1. **Integrating Factor (I.F.):** $I.F. = e^{{\int {p_const} \, dx}} = e^{{{p_const}x}}$")
            st.write(rf"2. **Multiply across:** $\frac{{d}}{{dx}}[y e^{{{p_const}x}}] = {q_const} e^{{{p_const}x}}$")
            st.write(rf"3. **Integrate both sides:** $y e^{{{p_const}x}} = \int {q_const} e^{{{p_const}x}} dx = \frac{{{q_const}}}{{{p_const}}} e^{{{p_const}x}} + C$")
            y_particular_steady = q_const / p_const if p_const != 0 else 0
            c_val = y0_in - y_particular_steady
            st.write(rf"4. **General Solution:** $y(x) = {y_particular_steady:.4f} + C e^{{-{p_const}x}}$")
            st.write(rf"5. **Apply $y(0) = {y0_in}$:** ${y0_in} = {y_particular_steady:.4f} + C \implies C = {c_val:.4f}$")
            sign_str = "+" if c_val >= 0 else "-"
            st.success(rf"**Unique Particular Solution:** $y(x) = {y_particular_steady:.4f} {sign_str} {abs(c_val):.4f} e^{{-{p_const}x}}$")

        else:
            st.markdown("Solve $a \\frac{d^2y}{dx^2} + b \\frac{dy}{dx} + c y = 0$ with $y(0) = y_0$ and $y'(0) = v_0$.")
            col_a1, col_a2, col_a3 = st.columns(3)
            with col_a1:
                a_ode = st.number_input("a (coeff y''):", value=1.0, step=0.5)
            with col_a2:
                b_ode = st.number_input("b (coeff y'):", value=-5.0, step=0.5)
            with col_a3:
                c_ode = st.number_input("c (coeff y):", value=6.0, step=0.5)

            col_ic1, col_ic2 = st.columns(2)
            with col_ic1:
                y0_ode = st.number_input("Initial Position y(0):", value=4.0, step=0.5)
            with col_ic2:
                v0_ode = st.number_input("Initial Velocity y'(0):", value=7.0, step=0.5)

            disc_ode = b_ode ** 2 - 4 * a_ode * c_ode
            st.markdown("#### 📝 Step-by-Step Auxiliary Equation Solution:")
            st.write(f"1. **Auxiliary Equation:** $({a_ode})m^2 + ({b_ode})m + ({c_ode}) = 0$")
            st.write(f"2. **Discriminant $\\Delta = b^2 - 4ac$:** `{disc_ode:.4f}`")
            if disc_ode > 0:
                m1 = (-b_ode + np.sqrt(disc_ode)) / (2 * a_ode)
                m2 = (-b_ode - np.sqrt(disc_ode)) / (2 * a_ode)
                st.write(f"3. **Roots:** Real & Distinct: $m_1 = {m1:.4f}, m_2 = {m2:.4f}$")
                st.write(f"4. **General Solution:** $y(x) = C_1 e^{{{m1:.2f}x}} + C_2 e^{{{m2:.2f}x}}$")
                C2 = (v0_ode - m1 * y0_ode) / (m2 - m1)
                C1 = y0_ode - C2
                st.success(f"**Particular Solution:** $y(x) = {C1:.4f} e^{{{m1:.2f}x}} + {C2:.4f} e^{{{m2:.2f}x}}$")
            elif abs(disc_ode) < 1e-6:
                m_rep = -b_ode / (2 * a_ode)
                st.write(f"3. **Roots:** Repeated Real: $m = {m_rep:.4f}$")
                st.write(f"4. **General Solution:** $y(x) = (C_1 + C_2 x) e^{{{m_rep:.2f}x}}$")
                C1 = y0_ode
                C2 = v0_ode - m_rep * C1
                st.success(f"**Particular Solution:** $y(x) = ({C1:.4f} + {C2:.4f}x) e^{{{m_rep:.2f}x}}$")
            else:
                alpha_r = -b_ode / (2 * a_ode)
                beta_r = np.sqrt(-disc_ode) / (2 * a_ode)
                st.write(f"3. **Roots:** Complex Conjugates: $\\alpha \\pm \\beta i = {alpha_r:.4f} \\pm {beta_r:.4f}i$")
                st.write(f"4. **General Solution:** $y(x) = e^{{{alpha_r:.2f}x}}[C_1 \\cos({beta_r:.2f}x) + C_2 \\sin({beta_r:.2f}x)]$")
                C1 = y0_ode
                C2 = (v0_ode - alpha_r * C1) / beta_r
                st.success(f"**Particular Solution:** $y(x) = e^{{{alpha_r:.2f}x}}[{C1:.4f} \\cos({beta_r:.2f}x) + {C2:.4f} \\sin({beta_r:.2f}x)]$")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Order & Degree:** Order = highest derivative present; Degree = power of highest derivative (when polynomial).
        - **First-Order Linear ODE:** $\frac{dy}{dx} + P(x)y = Q(x) \implies I.F. = e^{\int P(x)dx} \implies y = \frac{1}{I.F.}\left[\int Q(x)I.F. dx + C\right]$.
        - **Second-Order Auxiliary Equation:** $a m^2 + b m + c = 0$.
          - $\Delta > 0$: $y = C_1 e^{m_1 x} + C_2 e^{m_2 x}$
          - $\Delta = 0$: $y = (C_1 + C_2 x) e^{m x}$
          - $\Delta < 0$: $y = e^{\alpha x}[C_1 \cos(\beta x) + C_2 \sin(\beta x)]$
        - **Non-homogeneous ODEs:** $y = y_c + y_p$ (Complementary Function + Particular Integral).
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Solve dy/dx + 2y = 6 with y(0) = 1"):
        st.write("I.F. $= e^{2x}$. $\\frac{d}{dx}[y e^{2x}] = 6e^{2x} \\implies y e^{2x} = 3e^{2x} + C \\implies y = 3 + C e^{-2x}$. Using $y(0)=1 \\implies 1 = 3 + C \\implies C = -2$. Particular solution: $y(x) = 3 - 2e^{-2x}$.")
    with st.expander("Example 2: Classify roots of y'' - 4y' + 4y = 0"):
        st.write("Auxiliary equation $m^2 - 4m + 4 = (m - 2)^2 = 0$. Repeated real root $m = 2$. Critically damped motion with solution $y = (C_1 + C_2 x)e^{2x}$.")
    st.markdown("🔗 **References:** Bird (2021), *Higher Engineering Mathematics*, Chapters 48 & 50.")


elif selected_module == "🔲 Module 7: Linear Algebra & Matrix Transformations":
    st.header("Module 7: Linear Algebra & Matrix Transformations")
    st.markdown("Matrices represent linear transformations between vector spaces: $T(x) = Ax$.")

    u7_mode = st.radio("Choose Mode:", ["Interactive Transformation Visualizer", "🖼️ Matrix Visualizer & Image Export", "🧮 Matrix Algebra & System Solver (Ax = b)"], horizontal=True)

    if u7_mode == "Interactive Transformation Visualizer":
        col_la1, col_la2 = st.columns([1, 2])
        with col_la1:
            preset = st.selectbox("Transformation Preset:", ["Custom Matrix", "90° Rotation", "Uniform Scaling (2x)", "Reflection (X-axis)", "Shear (Horizontal)", "Projection (Singular)"])
            if preset == "Custom Matrix":
                m11 = st.slider("a11", -2.0, 2.0, 1.0, 0.1)
                m12 = st.slider("a12", -2.0, 2.0, 0.0, 0.1)
                m21 = st.slider("a21", -2.0, 2.0, 0.0, 0.1)
                m22 = st.slider("a22", -2.0, 2.0, 1.0, 0.1)
            elif preset == "90° Rotation":
                m11, m12, m21, m22 = 0.0, -1.0, 1.0, 0.0
            elif preset == "Uniform Scaling (2x)":
                m11, m12, m21, m22 = 2.0, 0.0, 0.0, 2.0
            elif preset == "Reflection (X-axis)":
                m11, m12, m21, m22 = 1.0, 0.0, 0.0, -1.0
            elif preset == "Shear (Horizontal)":
                m11, m12, m21, m22 = 1.0, 1.0, 0.0, 1.0
            else:
                m11, m12, m21, m22 = 1.0, 0.0, 0.0, 0.0

            A_mat = np.array([[m11, m12], [m21, m22]])
            det_val = float(np.linalg.det(A_mat))
            st.metric("Determinant det(A) (Area Scale)", f"{det_val:.2f}")
            if abs(det_val) < 1e-5:
                st.error("Matrix is **Singular** (det = 0). 2D area collapses into a 1D line or point.")
            else:
                st.success("Matrix is **Invertible** (det ≠ 0). Unique solutions exist.")

        with col_la2:
            unit_sq = np.array([[0, 1, 1, 0, 0], [0, 0, 1, 1, 0]])
            trans_sq = A_mat @ unit_sq
            col1_t = A_mat @ np.array([1, 0])
            col2_t = A_mat @ np.array([0, 1])

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=unit_sq[0], y=unit_sq[1], mode="lines+markers", name="Original Unit Square", line=dict(color=PALETTE["slate"], dash="dot", width=2)))
            fig.add_trace(go.Scatter(x=trans_sq[0], y=trans_sq[1], mode="lines+markers", fill="toself", name="Transformed Ax", line=dict(color=PALETTE["primary"], width=3), fillcolor="rgba(37, 99, 235, 0.16)"))
            fig.add_trace(go.Scatter(x=[0, col1_t[0]], y=[0, col1_t[1]], mode="lines+markers", name="Col 1 (A e₁)", line=dict(color=PALETTE["accent"], width=3.5), marker=dict(size=8)))
            fig.add_trace(go.Scatter(x=[0, col2_t[0]], y=[0, col2_t[1]], mode="lines+markers", name="Col 2 (A e₂)", line=dict(color=PALETTE["secondary"], width=3.5), marker=dict(size=8)))
            style_figure(fig, "Geometric Action of Matrix A on 2D Space", x_title="x", y_title="y", height=500, equal_aspect=True, x_range=[-4, 4], y_range=[-4, 4])
            st.plotly_chart(fig, use_container_width=True)

    elif u7_mode == "🖼️ Matrix Visualizer & Image Export":
        st.subheader("🖼️ Interactive Matrix Diagram Builder & Image Exporter")
        st.markdown("Build and style any matrix (e.g., $3 \\times 3$), inspect its structural properties, and download a high-resolution PNG diagram.")

        dim_choice = st.radio("Choose Matrix Dimension:", ["2 x 2", "3 x 3", "4 x 4"], horizontal=True, index=1)
        dim = int(dim_choice[0])

        col_cfg1, col_cfg2 = st.columns([1, 1])
        with col_cfg1:
            matrix_preset = st.selectbox(
                "Load a special matrix preset:",
                ["Identity Matrix", "Diagonal Matrix", "Symmetric Matrix", "Orthogonal Permutation", "Upper Triangular", "Zero Matrix", "Manual Input"]
            )
        with col_cfg2:
            cmap_choice = st.selectbox("Color Palette for Export:", ["Blues", "viridis", "coolwarm", "magma", "YlGnBu"])

        if matrix_preset == "Identity Matrix":
            mat_data = np.eye(dim)
        elif matrix_preset == "Diagonal Matrix":
            mat_data = np.diag([float(i + 2) for i in range(dim)])
        elif matrix_preset == "Symmetric Matrix":
            base = np.arange(1, dim * dim + 1).reshape((dim, dim))
            mat_data = (base + base.T) / 2.0
        elif matrix_preset == "Orthogonal Permutation":
            mat_data = np.roll(np.eye(dim), shift=1, axis=1)
        elif matrix_preset == "Upper Triangular":
            mat_data = np.triu(np.arange(1, dim * dim + 1).reshape((dim, dim)))
        elif matrix_preset == "Zero Matrix":
            mat_data = np.zeros((dim, dim))
        else:
            mat_data = np.eye(dim)

        st.markdown(f"**Edit {dim}×{dim} Matrix Entries:**")
        entry_cols = st.columns(dim)
        user_mat = np.zeros((dim, dim))
        for j in range(dim):
            with entry_cols[j]:
                for i in range(dim):
                    default_v = float(mat_data[i, j])
                    user_mat[i, j] = st.number_input(f"A[{i+1},{j+1}]", value=default_v, step=1.0, key=f"mat_cell_{dim}_{i}_{j}")

        is_sym = np.allclose(user_mat, user_mat.T)
        is_diag = np.allclose(user_mat, np.diag(np.diagonal(user_mat)))
        is_ident = np.allclose(user_mat, np.eye(dim))
        is_ortho = np.allclose(user_mat @ user_mat.T, np.eye(dim))
        det_m = float(np.linalg.det(user_mat))
        rank_m = int(np.linalg.matrix_rank(user_mat))
        trace_m = float(np.trace(user_mat))

        col_res1, col_res2 = st.columns([1, 1])
        with col_res1:
            st.markdown("#### 🔍 Matrix Properties")
            prop_badges = []
            if is_ident:
                prop_badges.append("✅ Identity")
            if is_diag:
                prop_badges.append("✅ Diagonal")
            if is_sym:
                prop_badges.append("✅ Symmetric")
            if is_ortho:
                prop_badges.append("✅ Orthogonal (QᵀQ = I)")
            if abs(det_m) > 1e-5:
                prop_badges.append("✅ Invertible / Non-Singular")
            else:
                prop_badges.append("❌ Singular (det = 0)")
            for b in prop_badges:
                st.markdown(f"- **{b}**")

            st.write(f"- **Determinant:** `{det_m:.4f}`")
            st.write(f"- **Trace (sum of diagonal):** `{trace_m:.4f}`")
            st.write(f"- **Matrix Rank:** `{rank_m}` of `{dim}`")

        with col_res2:
            st.markdown("#### 📥 Download Publication Diagram")
            img_bytes = generate_matrix_image(user_mat, title=f"{dim}x{dim} Matrix Representation", colormap=cmap_choice)
            st.image(img_bytes, caption=f"Generated {dim}x{dim} Matrix Diagram", use_container_width=True)
            st.download_button(
                label=f"💾 Download {dim}x{dim} Matrix Image (PNG)",
                data=img_bytes,
                file_name=f"matrix_{dim}x{dim}.png",
                mime="image/png"
            )

    else:
        st.subheader("🧮 Matrix Operations & Linear System Solver (Ax = b)")
        st.markdown("Solve systems of linear equations: $\\begin{bmatrix} a_{11} & a_{12} \\\\ a_{21} & a_{22} \\end{bmatrix} \\begin{bmatrix} x \\\\ y \\end{bmatrix} = \\begin{bmatrix} b_1 \\\\ b_2 \\end{bmatrix}$.")
        col_m1, col_m2, col_m3 = st.columns(3)
        with col_m1:
            a11_s = st.number_input("a11:", value=2.0, step=1.0)
            a21_s = st.number_input("a21:", value=4.0, step=1.0)
        with col_m2:
            a12_s = st.number_input("a12:", value=3.0, step=1.0)
            a22_s = st.number_input("a22:", value=-1.0, step=1.0)
        with col_m3:
            b1_s = st.number_input("b1:", value=8.0, step=1.0)
            b2_s = st.number_input("b2:", value=5.0, step=1.0)

        A_sys = np.array([[a11_s, a12_s], [a21_s, a22_s]])
        b_vec = np.array([b1_s, b2_s])
        det_sys = float(np.linalg.det(A_sys))

        st.markdown("#### 📝 Step-by-Step System Solution:")
        st.write(f"1. **Coefficient Matrix Determinant:** $\\det(A) = ({a11_s})({a22_s}) - ({a12_s})({a21_s}) = {det_sys:.4f}$")
        if abs(det_sys) > 1e-5:
            sol = np.linalg.solve(A_sys, b_vec)
            inv_A = np.linalg.inv(A_sys)
            st.write("2. **Matrix Inverse $A^{-1}$:**")
            st.write(inv_A)
            st.success(f"**Unique Solution:** $x = {sol[0]:.4f}, \\quad y = {sol[1]:.4f}$")
        else:
            st.error(r"Matrix is singular ($\det(A) = 0$). The system has either infinitely many solutions or no solution!")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Matrix Multiplication:** $AB \ne BA$ (non-commutative in general).
        - **Orthogonal Matrix:** $Q^T Q = Q Q^T = I \implies Q^{-1} = Q^T$. Preserves lengths and angles (vital in robotics and graphics).
        - **Kernel (Null Space):** $\text{Ker}(A) = \{x : Ax = 0\}$.
        - **Rank-Nullity Theorem:** $\text{Rank}(T) + \text{Nullity}(T) = \dim(V)$.
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Find the inverse of A = [[1, 2], [3, 4]]"):
        st.write("Determinant $= (1)(4) - (2)(3) = -2$. $A^{-1} = -\\frac{1}{2} \\begin{bmatrix} 4 & -2 \\\\ -3 & 1 \\end{bmatrix} = \\begin{bmatrix} -2 & 1 \\\\ 1.5 & -0.5 \\end{bmatrix}$.")
    st.markdown("🔗 **References:** Gilbert Strang (2023), *Introduction to Linear Algebra*, Chapters 1, 2, & 8.")


elif selected_module == "📐 Module 8: Orthogonality, Projections & Least Squares":
    st.header("Module 8: Orthogonality, Projections & Least Squares")
    st.markdown("Orthogonal projections find the closest point in a subspace; least squares finds the best approximate solution to inconsistent systems $Ax = b$.")

    u8_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Projection & Least Squares Calculator"], horizontal=True)

    if u8_mode == "Interactive Visualizer":
        ortho_choice = st.selectbox("Select Visual View:", ["Vector Dot Product & Orthogonal Projection", "Least Squares Regression Line"])
        if "Vector Dot Product" in ortho_choice:
            col_op1, col_op2 = st.columns([1, 2])
            with col_op1:
                ux = st.slider("u_x:", -4.0, 5.0, 4.0, 0.5)
                uy = st.slider("u_y:", -4.0, 5.0, 2.0, 0.5)
                vx = st.slider("v_x:", -4.0, 5.0, 2.0, 0.5)
                vy = st.slider("v_y:", -4.0, 5.0, 2.0, 0.5)
                u_v = np.array([ux, uy])
                v_v = np.array([vx, vy])
                v_norm_sq = float(np.dot(v_v, v_v))
                if v_norm_sq > 1e-5:
                    p_vec = (np.dot(u_v, v_v) / v_norm_sq) * v_v
                    e_vec = u_v - p_vec
                    st.write(f"**u · v:** `{np.dot(u_v, v_v):.2f}`")
                    st.write(f"**Projection:** `[{p_vec[0]:.2f}, {p_vec[1]:.2f}]`")
                    st.write(f"**Residual e:** `[{e_vec[0]:.2f}, {e_vec[1]:.2f}]`")
                    st.metric("Orthogonality e · v", f"{np.dot(e_vec, v_v):.5f}")

            with col_op2:
                fig = go.Figure()
                if v_norm_sq > 1e-5:
                    span_x = np.array([-6, 6]) * v_v[0] / (np.linalg.norm(v_v) + 1e-5)
                    span_y = np.array([-6, 6]) * v_v[1] / (np.linalg.norm(v_v) + 1e-5)
                    fig.add_trace(go.Scatter(x=span_x, y=span_y, mode="lines", name="Span(v)", line=dict(color=PALETTE["slate"], dash="dot", width=1.8)))
                    fig.add_trace(go.Scatter(x=[0, v_v[0]], y=[0, v_v[1]], mode="lines+markers", name="Vector v", line=dict(color=PALETTE["secondary"], width=4), marker=dict(size=8)))
                    fig.add_trace(go.Scatter(x=[0, u_v[0]], y=[0, u_v[1]], mode="lines+markers", name="Vector u", line=dict(color=PALETTE["primary"], width=4), marker=dict(size=8)))
                    fig.add_trace(go.Scatter(x=[0, p_vec[0]], y=[0, p_vec[1]], mode="lines+markers", name="proj_v(u)", line=dict(color=PALETTE["amber"], width=4), marker=dict(size=8)))
                    fig.add_trace(go.Scatter(x=[p_vec[0], u_v[0]], y=[p_vec[1], u_v[1]], mode="lines", name="Residual e (⟂ v)", line=dict(color=PALETTE["accent"], dash="dash", width=3)))
                style_figure(fig, "Orthogonal Projection & Residual Vector (1:1 Aspect Ratio)", x_title="x", y_title="y", height=480, equal_aspect=True, x_range=[-5.5, 6], y_range=[-5.5, 6])
                st.plotly_chart(fig, use_container_width=True)
        else:
            noise = st.slider("Measurement Noise:", 0.0, 3.0, 1.0, 0.2)
            rng = np.random.default_rng(42)
            xp = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
            yp = 1.5 * xp + 2.0 + rng.normal(0, noise, len(xp))
            A_ls = np.vstack([xp, np.ones(len(xp))]).T
            m_ls, c_ls = np.linalg.lstsq(A_ls, yp, rcond=None)[0]
            y_pred = m_ls * xp + c_ls
            res = yp - y_pred

            res_x, res_y = [], []
            for xi, yi, yhat in zip(xp, yp, y_pred):
                res_x.extend([xi, xi, None])
                res_y.extend([yi, yhat, None])

            fig = go.Figure()
            fig.add_trace(go.Scatter(x=res_x, y=res_y, mode="lines", name="Residuals", line=dict(color=PALETTE["accent"], dash="dash", width=2)))
            fig.add_trace(go.Scatter(x=xp, y=yp, mode="markers", name="Observed Data b", marker=dict(color=PALETTE["primary"], size=11, line=dict(color="white", width=1.5))))
            fig.add_trace(go.Scatter(x=xp, y=y_pred, mode="lines", name=f"Fit: {m_ls:.2f}x + {c_ls:.2f}", line=dict(color=PALETTE["secondary"], width=3)))
            style_figure(fig, "Least Squares Fit Minimizing Residual Sum of Squares", x_title="x", y_title="y", height=460)
            st.plotly_chart(fig, use_container_width=True)
            st.metric("Total Squared Residual Error ||r||²", f"{np.sum(res ** 2):.4f}")

    else:
        st.subheader("🧮 Vector Projection & Least Squares Calculator")
        c_mode = st.radio("Calculation Type:", ["2D Vector Projection", "Least Squares Fitting from Custom Coordinates"], horizontal=True)

        if "2D Vector" in c_mode:
            col_u1, col_u2 = st.columns(2)
            with col_u1:
                u1 = st.number_input("u₁:", value=4.0)
                u2 = st.number_input("u₂:", value=2.0)
            with col_u2:
                v1 = st.number_input("v₁:", value=1.0)
                v2 = st.number_input("v₂:", value=1.0)

            dot_uv = u1 * v1 + u2 * v2
            dot_vv = v1 ** 2 + v2 ** 2
            if dot_vv > 1e-6:
                scale_p = dot_uv / dot_vv
                proj_x = scale_p * v1
                proj_y = scale_p * v2
                err_x = u1 - proj_x
                err_y = u2 - proj_y
                st.markdown("#### 📝 Step-by-Step Projection Results:")
                st.write(f"1. **Inner Product $\\langle u, v \\rangle$:** $({u1})({v1}) + ({u2})({v2}) = {dot_uv:.4f}$")
                st.write(f"2. **Norm Squared $\\langle v, v \\rangle$:** $({v1})^2 + ({v2})^2 = {dot_vv:.4f}$")
                st.success(f"**Orthogonal Projection $\\text{{proj}}_v(u)$:** $\\begin{{bmatrix}} {proj_x:.4f} \\\\ {proj_y:.4f} \\end{{bmatrix}}$")
                st.info(f"**Residual Error Vector $e = u - \\text{{proj}}_v(u)$:** $\\begin{{bmatrix}} {err_x:.4f} \\\\ {err_y:.4f} \\end{{bmatrix}}$")
                st.caption(f"Verification of orthogonality: $\\langle e, v \\rangle = ({err_x:.2f})({v1}) + ({err_y:.2f})({v2}) = {err_x * v1 + err_y * v2:.5f}$")
        else:
            st.markdown("Enter comma-separated values for observations:")
            x_str = st.text_input("X coordinates (comma-separated):", value="1, 2, 3")
            y_str = st.text_input("Y coordinates (comma-separated):", value="1, 2, 2")
            try:
                x_pts_c = np.array([float(x.strip()) for x in x_str.split(",")])
                y_pts_c = np.array([float(y.strip()) for y in y_str.split(",")])
                A_mat_c = np.vstack([x_pts_c, np.ones(len(x_pts_c))]).T
                AtA = A_mat_c.T @ A_mat_c
                Atb = A_mat_c.T @ y_pts_c
                sol_c = np.linalg.solve(AtA, Atb)
                st.write("**Normal Equations Matrix $A^T A$:**")
                st.write(AtA)
                st.write("**Vector $A^T b$:**")
                st.write(Atb)
                st.success(f"**Least Squares Fit:** $y = {sol_c[0]:.4f}x + {sol_c[1]:.4f}$")
            except Exception as e:
                st.error(f"Input error: {e}")

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Inner Product (Dot Product):** $\langle u, v \rangle = \sum u_i v_i = \|u\|\|v\|\cos\theta$.
        - **Orthogonality:** $u \perp v \iff \langle u, v \rangle = 0$.
        - **Orthogonal Projection:** $\text{proj}_v(u) = \frac{\langle u, v \rangle}{\langle v, v \rangle} v$.
        - **Least Squares Normal Equations:** $A^T A \hat{x} = A^T b \implies \hat{x} = (A^T A)^{-1} A^T b$.
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Project u = [4, 2]^T onto v = [1, 1]^T"):
        st.write("$\\langle u, v \\rangle = 4(1) + 2(1) = 6$. $\\langle v, v \\rangle = 1^2 + 1^2 = 2$. Projection $= (6/2)[1, 1]^T = [3, 3]^T$. Residual $e = [4, 2]^T - [3, 3]^T = [1, -1]^T$. Check: $\\langle e, v \\rangle = 1(1) + (-1)(1) = 0$.")
    st.markdown("🔗 **References:** Gilbert Strang (2023), *Introduction to Linear Algebra*, Chapter 4: Orthogonality.")


elif selected_module == "🌟 Module 9: Eigenvalues, Diagonalization & SVD":
    st.header("Module 9: Eigenvalues, Diagonalization & SVD")
    st.markdown("Eigenvalues and SVD reveal intrinsic geometric directions in matrices, powering **PCA, image compression, and AI**.")

    u9_mode = st.radio("Choose Mode:", ["Interactive Visualizer", "🧮 Eigenvalues & SVD Calculator"], horizontal=True)

    if u9_mode == "Interactive Visualizer":
        eig_choice = st.selectbox("Select Visual View:", ["Eigenvalues & Eigenvectors Transformation", "Singular Value Decomposition (SVD) Image Compression"])

        if "Eigenvalues & Eigenvectors" in eig_choice:
            col_ev1, col_ev2 = st.columns([1, 2])
            with col_ev1:
                matrix_source = st.selectbox(
                    "Matrix Selection:",
                    ["Preset: Diagonal Matrix [[2, 0], [0, 3]]",
                     "Preset: Symmetric Matrix [[2, 1], [1, 2]]",
                     "Preset: Pure Rotation 90° [[0, -1], [1, 0]] (Complex Roots)",
                     "Manual 2x2 Matrix Input"]
                )

                if "Diagonal" in matrix_source:
                    A = np.array([[2.0, 0.0], [0.0, 3.0]])
                elif "Symmetric" in matrix_source:
                    A = np.array([[2.0, 1.0], [1.0, 2.0]])
                elif "Pure Rotation" in matrix_source:
                    A = np.array([[0.0, -1.0], [1.0, 0.0]])
                else:
                    c1, c2 = st.columns(2)
                    with c1:
                        a11_e = st.number_input("a11", value=4.0, step=0.5)
                        a21_e = st.number_input("a21", value=2.0, step=0.5)
                    with c2:
                        a12_e = st.number_input("a12", value=1.0, step=0.5)
                        a22_e = st.number_input("a22", value=3.0, step=0.5)
                    A = np.array([[a11_e, a12_e], [a21_e, a22_e]])

                eigenvals, eigenvecs = np.linalg.eig(A)
                st.write("**Matrix A:**")
                st.write(A)
                st.write(f"**λ₁:** `{format_complex_num(eigenvals[0])}`")
                st.write(f"**λ₂:** `{format_complex_num(eigenvals[1])}`")

                has_complex = bool(np.iscomplex(eigenvals).any())
                if has_complex:
                    st.warning("⚠️ **Complex Eigenvalues Detected:** No real eigenvectors exist in ℝ². The matrix describes a rotation or oscillation without a fixed axis of stretch.")

            with col_ev2:
                angles = np.linspace(0, 2 * np.pi, 180)
                circle = np.array([np.cos(angles), np.sin(angles)])
                transformed_circle = np.real(A @ circle).astype(float)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=circle[0].tolist(), y=circle[1].tolist(), mode="lines", name="Unit Circle", line=dict(color=PALETTE["slate"], dash="dot", width=2)))
                fig.add_trace(go.Scatter(x=transformed_circle[0].tolist(), y=transformed_circle[1].tolist(), mode="lines", fill="toself", fillcolor="rgba(37, 99, 235, 0.08)", name="Transformed Ellipse (Ax)", line=dict(color=PALETTE["primary"], width=2.5)))

                eig_colors = [PALETTE["accent"], PALETTE["secondary"]]
                if not has_complex:
                    for i in range(2):
                        v_orig = np.real(eigenvecs[:, i]).astype(float)
                        v_trans = np.real(A @ v_orig).astype(float)
                        lam_val = float(np.real(eigenvals[i]))
                        fig.add_trace(go.Scatter(x=[0.0, float(v_orig[0])], y=[0.0, float(v_orig[1])], mode="lines+markers", name=f"Eigenvector v{i+1}", line=dict(color=eig_colors[i], width=3.5), marker=dict(size=8)))
                        fig.add_trace(go.Scatter(x=[0.0, float(v_trans[0])], y=[0.0, float(v_trans[1])], mode="lines+markers", name=f"Av{i+1} = {lam_val:.2f} v{i+1}", line=dict(color=eig_colors[i], width=3, dash="dash"), marker=dict(size=8)))

                style_figure(fig, "Eigenvectors Preserving Direction Under Transformation", x_title="x", y_title="y", height=510, equal_aspect=True, x_range=[-5, 5], y_range=[-5, 5])
                st.plotly_chart(fig, use_container_width=True)

        else:
            st.subheader("Singular Value Decomposition (SVD) & Low-Rank Compression")
            st.markdown("Decomposes $A = U \\Sigma V^T$. Truncating to rank $k$ provides the optimal approximation (Eckart-Young Theorem).")

            data_source = st.radio("Choose SVD Data Source:", ["Synthetic Math Pattern (60x60)", "Upload Custom Image (PNG/JPG)", "Custom Numeric Matrix (5x5)"], horizontal=True)

            is_image = False
            if data_source == "Synthetic Math Pattern (60x60)":
                x_grid = np.linspace(-3, 3, 60)
                y_grid = np.linspace(-3, 3, 60)
                X_p, Y_p = np.meshgrid(x_grid, y_grid)
                svd_matrix = np.sin(X_p) * np.cos(Y_p) + 0.5 * np.exp(-(X_p ** 2 + Y_p ** 2))
            elif data_source == "Upload Custom Image (PNG/JPG)":
                is_image = True
                uploaded_file = st.file_uploader("Upload an image for SVD compression:", type=["png", "jpg", "jpeg"])
                if uploaded_file is not None:
                    pil_img = Image.open(uploaded_file).convert("L")
                    pil_img = pil_img.resize((80, 80))
                    svd_matrix = np.array(pil_img, dtype=float) / 255.0
                else:
                    st.info("Using default checkerboard pattern until you upload an image.")
                    svd_matrix = np.kron([[1, 0] * 4, [0, 1] * 4] * 4, np.ones((8, 8)))
            else:
                st.markdown("**5x5 Custom Matrix:**")
                svd_matrix = np.array([
                    [5.0, 4.0, 3.0, 2.0, 1.0],
                    [4.0, 5.0, 4.0, 3.0, 2.0],
                    [3.0, 4.0, 5.0, 4.0, 3.0],
                    [2.0, 3.0, 4.0, 5.0, 4.0],
                    [1.0, 2.0, 3.0, 4.0, 5.0]
                ])

            U_s, S_s, Vt_s = np.linalg.svd(svd_matrix, full_matrices=False)
            total_k = len(S_s)

            col_s1, col_s2 = st.columns([1, 2])
            with col_s1:
                k_val = st.slider("Retained Singular Values (Rank-k):", 1, total_k, min(3, total_k), 1)
                S_k = np.zeros_like(S_s)
                S_k[:k_val] = S_s[:k_val]
                reconstructed = np.real(U_s @ np.diag(S_k) @ Vt_s)

                exp_var = float(np.sum(S_s[:k_val] ** 2) / np.sum(S_s ** 2) * 100)
                st.metric("Cumulative Explained Variance", f"{exp_var:.2f}%")
                comp_ratio = float((k_val * (svd_matrix.shape[0] + svd_matrix.shape[1] + 1)) / svd_matrix.size * 100)
                st.metric("Storage Needed vs Original", f"{comp_ratio:.1f}%")

            with col_s2:
                cscale = "Gray" if is_image else "Viridis"
                fig_svd = make_subplots(rows=1, cols=2, subplot_titles=["Original Matrix", f"Rank-{k_val} Truncated SVD"])
                fig_svd.add_trace(go.Heatmap(z=svd_matrix.tolist(), colorscale=cscale, showscale=False), row=1, col=1)
                fig_svd.add_trace(go.Heatmap(z=reconstructed.tolist(), colorscale=cscale, showscale=False), row=1, col=2)
                fig_svd.update_yaxes(autorange="reversed", scaleanchor="x", scaleratio=1, row=1, col=1)
                fig_svd.update_yaxes(autorange="reversed", scaleanchor="x2", scaleratio=1, row=1, col=2)
                fig_svd.update_layout(template="plotly_white", height=440, margin=dict(l=30, r=30, t=60, b=30))
                st.plotly_chart(fig_svd, use_container_width=True)

    else:
        st.subheader("🧮 Eigenvalues & Diagonalization Calculator")
        st.markdown("Compute eigenvalues, eigenvectors, and matrix powers $A^k = P D^k P^{-1}$.")
        col_m1, col_m2 = st.columns(2)
        with col_m1:
            a11_c = st.number_input("a11:", value=4.0, step=0.5)
            a21_c = st.number_input("a21:", value=2.0, step=0.5)
        with col_m2:
            a12_c = st.number_input("a12:", value=1.0, step=0.5)
            a22_c = st.number_input("a22:", value=3.0, step=0.5)

        pow_k = st.number_input("Power k to compute A^k:", value=5, min_value=1, max_value=20, step=1)
        A_calc = np.array([[a11_c, a12_c], [a21_c, a22_c]])

        evals_c, evecs_c = np.linalg.eig(A_calc)
        st.markdown("#### 📝 Step-by-Step Eigendecomposition:")
        st.write(f"1. **Characteristic Equation:** $\\det(A - \\lambda I) = ({a11_c} - \\lambda)({a22_c} - \\lambda) - ({a12_c})({a21_c}) = 0$")
        st.write(f"2. **Eigenvalues:** $\\lambda_1 = {format_complex_num(evals_c[0])}, \\quad \\lambda_2 = {format_complex_num(evals_c[1])}$")
        if not np.iscomplex(evals_c).any():
            st.write("3. **Eigenvector Matrix P:**")
            st.write(np.real(evecs_c))
            Ak = np.linalg.matrix_power(A_calc, int(pow_k))
            st.success(f"**Computed Matrix Power $A^{{{int(pow_k)}}}$:**")
            st.write(Ak)

    st.markdown("---")
    st.subheader("📐 Key Formulas & Essential Definitions")
    st.markdown(
        r"""
        - **Eigenvalue Equation:** $A v = \lambda v \iff \det(A - \lambda I) = 0$.
        - **Matrix Diagonalization:** $A = P D P^{-1}$ where $P$ has eigenvectors as columns and $D$ has eigenvalues on the diagonal.
        - **Powers of a Matrix:** $A^k = P D^k P^{-1}$ (computing powers of diagonal matrices is $O(n)$ instead of $O(n^3)$).
        - **Spectral Theorem:** Every real symmetric matrix $A = A^T$ can be orthogonally diagonalized: $A = Q D Q^T$ with real eigenvalues.
        - **Singular Value Decomposition (SVD):** $A = U \Sigma V^T$ exists for *every* matrix (square or rectangular). Singular values $\sigma_i = \sqrt{\lambda_i(A^T A)}$.
        - **Eckart–Young Theorem:** Truncated SVD provides the mathematically optimal rank-$k$ approximation minimizing Frobenius error $\|A - A_k\|_F$.
        """
    )
    st.markdown("---")
    st.subheader("📝 Practice Examples & Further Reading")
    with st.expander("Example 1: Find the eigenvalues and eigenvectors of A = [[4, 1], [2, 3]]"):
        st.write("$\\det(A - \\lambda I) = (4 - \\lambda)(3 - \\lambda) - 2 = \\lambda^2 - 7\\lambda + 10 = (\\lambda - 5)(\\lambda - 2) = 0$. Eigenvalues $\\lambda_1 = 5, \\lambda_2 = 2$. Eigenvectors: for $\\lambda = 5 \\implies [1, 1]^T$; for $\\lambda = 2 \\implies [1, -2]^T$.")
    with st.expander("Example 2: Why is SVD used for image compression?"):
        st.write("A grayscale $1000 \\times 1000$ image has 1,000,000 pixels. Retaining the first 50 singular values and vectors requires storing only $50(1000 + 1000 + 1) = 100,050$ numbers — a 90% reduction in storage while retaining >95% of visual information.")
    st.markdown("🔗 **References:** Gilbert Strang (2023), *Introduction to Linear Algebra*, Chapters 6 & 7: Eigenvalues and SVD.")


st.markdown("---")
st.caption("Computational Mathematics Studio — Interactive visual explorer powered by NumPy, Plotly, Matplotlib & Streamlit.")
