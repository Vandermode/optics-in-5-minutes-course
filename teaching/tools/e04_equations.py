"""Physical annotations and local numerical examples for the E04 lesson."""
from course_math import annotated, display, inline, part, words as w


def control_units():
    """Symbols on sliders copied from the main lab or the spectrum experiment."""
    controls = {
        "spectrum-width": (r"\Delta\lambda", "nm"), "spectrum-path": (r"\Delta L", "μm"),
        "balance": ("I_2", ""), "phase": (r"\phi", "°"), "jitter": (r"\delta\phi_{\max}", "°"),
        "bandwidth": (r"\sigma_\nu", "THz"), "baseline": ("d", "μm"),
        "delay": (r"\tau", "fs"), "angle": (r"\Theta", "mrad"),
        "explore-interference-balance": ("I_2", ""), "explore-interference-coherence": (r"|\gamma_{12}|", ""),
        "two-frequencies-fraction": ("p", ""), "two-frequencies-delay": (r"\tau", "fs"),
        "uniform-source-spacing": ("d", "μm"), "mode-powers-fraction": ("w_2", ""),
        "speckle-average-weight": ("w_2", ""),
    }
    return "".join(f'<template translate="no" id="eq-unit-{key}">{inline(tex)} {unit}</template>'
                   for key, (tex, unit) in controls.items())


def readout(source, label, initial):
    return f'<p class="eq-result"><span>{label}</span> · <output data-result-source="{source}">{initial}</output></p>'


def camera(key):
    return (display(r"I=\left\langle |U_1+U_2|^2\right\rangle")
            + annotated(key, "=", [
                part(r"I_1+I_2", "Individual intensities", "两束光各自的强度",
                     "Measure each beam with the other blocked. Their sum sets the background at this pixel.",
                     "轮流挡住一束光。两次单独读数相加，就是这个像素的背景强度。", control="explore-interference-balance"),
                part(r"2\operatorname{Re}\langle U_1 U_2^*\rangle", "Interference term", "干涉项",
                     "Only this term depends on the correlation between the fields. When it averages to zero, the camera reads the sum of the two intensities.",
                     "只有这一项取决于两束光场的相关性。当它的曝光平均值为零，相机读数就等于两束光各自强度之和。", op="+", control="explore-interference-coherence")], active=1)
            + readout("explore-interference-result-total", w("Pixel intensity in the experiment", "实验中的像素强度"), "4.00"))


def normalized_correlation(key):
    return annotated(key, r"\gamma_{12}=", [
        part(r"\langle U_1 U_2^*\rangle", "Mutual coherence", "两束光的互相干函数",
             r"The conjugate removes the common phase. This averaged product, \(\Gamma_{12}\), retains the relative phase.",
             r"取复共轭会消去共同的相位。这个平均乘积记为 \(\Gamma_{12}\)，保留的是相对相位。", control="explore-interference-coherence"),
        part(r"\frac{1}{\sqrt{I_1I_2}}", "Power normalization", "按光强归一化",
             "Dividing by the geometric mean removes the intensity units. The magnitude of the result lies between zero and one.",
             "除以两束光强度的几何平均，单位便消去。所得相干度的模介于零和一之间。", op=r"\cdot", control="explore-interference-balance")]
        ) + readout("explore-interference-coherence-value", w("Magnitude after normalization", "归一化后的模"), "1")


def visibility(key):
    return annotated(key, "V=", [
        part(r"\frac{2\sqrt{I_1I_2}}{I_1+I_2}", "Beam balance", "两束光的强度匹配程度",
             "For equal powers this factor is one. A weak second beam lowers the contrast even if the fields stay locked in phase.",
             "两束光等强时，这个因子为一。即使相对相位始终稳定，一束光太弱也会降低条纹对比度。", control="explore-interference-balance"),
        part(r"|\gamma_{12}|", "Degree of coherence", "相干度的模",
             "This is the fraction of the available fringe modulation that survives averaging. The beams have matched polarizations.",
             "这个因子表示平均后还能保留多少条纹调制。这里假设两束光的偏振相同。", op=r"\times", control="explore-interference-coherence")]
        ) + readout("explore-interference-result-visibility", w("Fringe visibility", "条纹可见度"), "1.00")


def beat_pair():
    key = "beat-exposure"
    formula = annotated("frequency-pairs", r"(j,k):", [
        part(r"a_j a_k^*", "Field-pair weight", "频率配对的权重",
             "Multiplying the field by its delayed conjugate pairs every frequency with every other one.",
             "把光场乘以延迟副本的复共轭，每个频率都会和所有频率配对。"),
        part(r"e^{i2\pi\nu_k\tau}", "Phase from the delay", "延迟引入的相位",
             "This angle is fixed during a measurement at a fixed delay.", "只要延迟固定，这个角度在曝光期间就不变。"),
        part(r"\left\langle e^{i2\pi(\nu_j-\nu_k)t}\right\rangle_t", "Beat during exposure", "曝光期间的拍频",
             "Different frequencies rotate and average away over many beats. Equal frequencies give one and leave the power times the delay phase.",
             "异频配对会旋转，经过许多拍频周期后平均趋于零。同频配对的这一项为一，于是留下功率与延迟相位的乘积。", control=key+"-duration")], active=2)
    return explorer(key, "", formula,
                    w("Compare a pair 10 THz apart with a same-frequency pair. Average over a rectangular exposure of duration T. One full beat takes 100 fs.",
                      "比较相差 10 THz 的一对频率与一对相同频率。相机在时长 T 内均匀曝光，一个完整的拍频周期是 100 fs。"),
                    [("duration", w("Exposure time", "曝光时长"), "T", 1, 300, 1, 50, " fs")],
                    [("different", w("Different frequencies · length of the average arrow", "异频配对的平均矢量模长"), "0.637"),
                     ("same", w("Same frequency · length of the average arrow", "同频配对的平均矢量模长"), "1.000")])


def spectrum_sum(continuous):
    if continuous:
        lhs = r"g^{(1)}(\tau)=\int_0^\infty"
        weight = r"\frac{S_\nu(\nu)}{P}"
        phase = r"e^{i2\pi\nu\tau}"
        controls = ("spectrum-width", "spectrum-path")
        result = readout("spectrum-visibility", w("Gaussian spectrum · correlation magnitude", "高斯光谱的相关幅值"), "0.417")
        why = w(r"Here \(P=\int_0^\infty S_\nu(\nu)\,\mathrm d\nu\) is the total power. The fraction of power in a slice is \(S_\nu(\nu)\,\mathrm d\nu/P\).",
                r"这里 \(P=\int_0^\infty S_\nu(\nu)\,\mathrm d\nu\) 是总功率。一个小频带所占的功率比例为 \(S_\nu(\nu)\,\mathrm d\nu/P\)。")
    else:
        lhs, weight, phase = r"g^{(1)}(\tau)\simeq\sum_k", r"\frac{P_k}{P}", r"e^{i2\pi\nu_k\tau}"
        controls = ("two-frequencies-fraction", "two-frequencies-delay")
        result = readout("two-frequencies-result-visibility", w("Two lines 10 THz apart · correlation magnitude", "两谱线相隔 10 THz 时的相关幅值"), "1.00")
        why = w(r"Each bin carries power \(P_k\). Its fraction of the total \(P=\sum_k P_k\) sets its arrow length.",
                r"第 \(k\) 个小频带的功率是 \(P_k\)。它占总功率 \(P=\sum_k P_k\) 的比例就是箭头长度。")
    return annotated("fourier-integral" if continuous else "frequency-sum", lhs, [
        ("", weight, w("Spectral weight", "光谱权重"), why, controls[0]),
        part(phase, "Rotating phase", "随频率旋转的相位",
             r"Delay \(\tau\) turns a frequency \(\nu\) through \(\nu\tau\) cycles. Adding these weighted arrows gives a Fourier transform.",
             r"延迟 \(\tau\) 使频率 \(\nu\) 的分量转过 \(\nu\tau\) 圈。把这些按功率加权的箭头相加，就得到傅里叶变换。", control=controls[1])],
        end=r"\mathrm d\nu" if continuous else "") + result


def gaussian_length():
    return annotated("gaussian-length", r"\ell_e=", [
        part(r"\frac{2\sqrt{\ln2}}{\pi}", "Gaussian shape factor", "高斯谱形系数",
             r"This factor is about 0.530 for a Gaussian power spectrum with frequency FWHM and a positive \(1/e\) coherence length.",
             r"取高斯功率谱的频率半高全宽，并把包络降到 \(1/e\) 的正光程差定义为相干长度时，这个系数约为 0.530。"),
        part(r"\frac{c}{\Delta\nu}", "Length set by bandwidth", "频宽决定的长度尺度",
             "Double the bandwidth while keeping the shape. This length and the measured coherence length both halve.",
             "保持谱形不变时，把带宽加倍，这个长度尺度和测得的相干长度都会减半。", op=r"\times", control="spectrum-width")]
        ) + readout("spectrum-length", w("Positive path difference at 1/e visibility", "可见度降至 1/e 时的正光程差"), "5.34 μm")


def spatial_integral():
    return annotated("angular-average", r"\gamma_{\rm s}(d)=\int", [
        part(r"\frac{B(\theta)}{\int B(\theta')\,\mathrm d\theta'}", "Angular weight", "各方向的亮度权重",
             "A bright source direction contributes a larger share of the fringe signal.",
             "光源在某个方向越亮，那个方向的条纹贡献占比越大。"),
        part(r"e^{i2\pi d\theta/\lambda}", "Fringe phase shift", "条纹的相位偏移",
             "For small angles the extra path is approximately the slit spacing times the angle. A broader source mixes more shifted patterns.",
             "在小角度近似下，额外光程约等于缝间距乘以入射角。光源角度越宽，叠加的条纹错位越多。", control="uniform-source-spacing")], end=r"\mathrm d\theta"
        ) + readout("uniform-source-result-signed", w("Uniform strip · signed correlation", "均匀条形光源的带符号相关"), "1.00")


def speckle_weights():
    return annotated("speckle-weights", r"N_{\rm eff}=", [
        part(r"(\sum_m w_m)^2", "Squared total weight", "总权重的平方",
             "Mean intensities add in proportion to the sum of the weights.",
             "平均强度按各图样的权重之和增加。"),
        part(r"\sum_m w_m^2", "Variance weight", "方差的权重",
             "For independent patterns, variances add with squared weights. A dominant pattern therefore counts more heavily than a weak one.",
             "对独立图样，方差按权重的平方相加。一个图样的权重越大，平均的效果就越接近只看这一幅。", op=r"\big/", control="speckle-average-weight")])


def modes():
    return (annotated("mutual-modes", r"J(x_1,x_2)=\sum_m", [
                part(r"w_m", "Mode power", "模式功率",
                     "This nonnegative eigenvalue sets how much power the mode carries.", "这个非负本征值决定该模式携带多少功率。", control="mode-powers-fraction"),
                part(r"\psi_m(x_1)\psi_m^*(x_2)", "Two-point field product", "两个位置的场乘积",
                     "One mode contributes its field at the first position times the conjugate field at the second. Equal positions give intensity.",
                     "一个模式贡献的是第一点的场乘以第二点场的复共轭。两点重合时就得到强度。")])
            + annotated("mode-pairs", r"\langle a_m a_n^*\rangle=", [
                part(r"w_m", "Mean mode power", "模式的平均功率", "The coefficient's mean squared magnitude is its mode power.",
                     "系数模平方的平均值就是该模式的功率。", control="mode-powers-fraction"),
                part(r"\delta_{mn}", "Equal-index test", "模式编号是否相同",
                     "This factor is one for the same mode and zero for two different modes. Cross terms vanish on averaging.",
                     "同一模式取一，不同模式取零。因此不同模式的交叉项平均后消失。")], active=1)
            + readout("mode-powers-result-total", w("Two-mode example · power fraction at the pixel", "双模式示例中落在像素上的功率占比"), "0.50"))


def explorer(key, title, formula, setup, sliders, readings, *, strip=False, visual=""):
    for name, label, tex, low, high, step, value, unit in sliders:
        ident = f"{key}-{name}"
        field = (f'<label class="eq-inline-slider" hidden for="{ident}"><span><span class="eq-control-name">{label}</span> {inline(tex)}</span>'
                        f'<output translate="no" for="{ident}" id="{ident}-value">{value}{unit}</output>'
                        f'<input type="range" id="{ident}" data-input="{name}" data-unit="{unit}"'
                        f' min="{low}" max="{high}" step="{step}" value="{value}"></label>')
        slot = f'<!--eq-input:{ident}-->'
        if slot not in formula:
            raise ValueError(f"Missing formula binding for {ident}")
        formula = formula.replace(slot, field, 1)
    readouts = "".join(f'<div><dt>{label}</dt><dd id="{key}-result-{name}" data-value="{name}">{initial}</dd></div>'
                       for name, label, initial in readings)
    fringe = (f'<div class="eq-fringes"><canvas width="512" height="42" role="img" '
              f'aria-label="{w("Interference fringes with the measured pixel at the centre", "干涉条纹，测量像素位于正中央")}"></canvas></div>') if strip else ''
    heading = f'<h3>{title}</h3>' if title else ""
    classes = "math-card eq-explorer" if title else "eq-explorer"
    instructions = f'<p class="eq-setup">{setup}</p>'
    body = instructions + formula + visual if visual else formula + instructions + fringe
    return (f'<div class="{classes}" id="{key}" data-experiment="{key}">{heading}'
            f'{body}'
            f'<dl class="eq-readings" aria-live="polite" aria-atomic="true">{readouts}</dl></div>')


def interference_explorer():
    key = "explore-interference"
    formula = annotated("interference-factors", "I=", [
        part(r"I_1+I_2", "Background", "背景强度",
             "Block each beam in turn and add the two readings. The background stays fixed when only phase or coherence changes.",
             "轮流挡住两束光，再把两次读数相加。单独改变相位或相干度时，背景保持不变。"),
        part(r"2\sqrt{I_1I_2}", "Available swing", "最大调制幅度",
             "Beam powers set how far interference can move the intensity above or below the background.",
             "两束光的强度决定干涉最多能让读数偏离背景多少。", op="+", control=key+"-balance"),
        part(r"|\gamma_{12}|", "Coherence", "相干度",
             "This fraction of the swing survives averaging. Set it to zero and the stripes disappear for every phase.",
             "这个比例表示平均后保留的调制幅度。调到零，无论相位如何变化，条纹都会消失。", op=r"\cdot", control=key+"-coherence"),
        part(r"\cos\phi", "Phase projection", "相位投影",
             "At zero degrees the cross term adds light at the marked pixel. At 180 degrees it subtracts the same amount.",
             "在标记的像素处，零度时干涉项使它变亮，180 度时使它变暗，变化量大小相同。", op=r"\cdot", control=key+"-phase")], active=2)
    return explorer(key, w("Explore the interference equation", "动手改变干涉公式"), formula,
                    w(r"Read the marked centre pixel. \(I_1=1\), and \(\phi\) includes the phase of the field correlation. The grey scale stays fixed.",
                      r"读数对应条纹正中央标记的像素。取 \(I_1=1\)，\(\phi\) 包含光场相关的相位。灰度标尺固定。"),
                    [("phase", w("Relative phase", "相对相位"), r"\phi", 0, 360, 5, 0, "°"),
                     ("coherence", w("Degree of coherence", "相干度的模"), r"|\gamma_{12}|", 0, 1, .01, 1, ""),
                     ("balance", w("Second-beam intensity", "第二束光的强度"), "I_2", .1, 1, .1, 1, "")],
                    [("base", w("Background", "背景强度"), "2.00"), ("cross", w("Interference term", "干涉项"), "+2.00"),
                     ("total", w("Pixel intensity", "像素强度"), "4.00"), ("visibility", w("Fringe visibility", "条纹可见度"), "1.00")], strip=True)


def two_lines():
    key = "two-frequencies"
    arrows = '<div class="phasor-sum" aria-hidden="true">' + "".join(
        f'<span class="phasor-part"><span class="phasor-dial"><i data-arrow="{name}"></i></span>'
        f'<span>{label}</span></span>{operator}'
        for name, label, operator in [
            ("first", w("First line", "第一条谱线"), "<b>+</b>"),
            ("second", w("Second line", "第二条谱线"), "<b>=</b>"),
            ("sum", w("Vector sum", "合成箭头"), "")]) + '</div>'
    formula = annotated("two-line-sum", r"|g^{(1)}|=\Bigl|", [
        part(r"1-p", "Reference line", "参考谱线", "Its share of the power sets the length of the reference arrow.",
             "这条谱线的功率占比决定参考箭头的长度。"),
        part(r"p", "Second line's share", "第二条谱线的功率占比", "Move power from one line to the other. Their shares always sum to one.",
             "在两条谱线之间重新分配功率。两条线的功率占比之和始终为一。", op="+", control=key+"-fraction"),
        part(r"e^{i2\pi\Delta\nu\,\tau}", "Relative rotation", "相对转角",
             "One line supplies the reference direction. The other turns relative to it at the frequency difference.",
             "取一条谱线的方向作参考，另一支箭头以两线的差频相对旋转。", control=key+"-delay")], end=r"\Bigr|")
    return explorer(key, "", formula,
                    w(r"The lines are 10 THz apart. Keep \(p=0.5\) and move the delay from 0 to 50 fs. The arrows turn from aligned to opposite and the visibility falls from 1 to 0. At 100 fs they line up again. Try changing the power share at 50 fs.",
                      r"两条谱线相隔 10 THz。保持 \(p=0.5\)，把延迟从 0 拖到 50 fs。两支等长箭头从同向变成反向，可见度从 1 降到 0。到 100 fs 时，它们又同向了。也可以在 50 fs 时改变功率占比，看看能否完全抵消。"),
                    [("fraction", w("Power fraction in the second line", "第二条谱线的功率占比"), "p", 0, 1, .01, .5, ""),
                     ("delay", w("Delay", "延迟"), r"\tau", 0, 100, 1, 0, " fs")],
                    [("angle", w("Relative angle", "相对转角"), "0°"), ("visibility", w("Fringe visibility", "条纹可见度"), "1.00")], visual=arrows)


def uniform_strip():
    key = "uniform-source"
    formula = annotated("strip-correlation", r"\gamma_{\rm s}=\operatorname{sinc}(q),\quad q=", [
        part("d", "Slit spacing", "缝间距", "Moving the slits apart increases the phase spread between source directions.",
             "拉大缝间距，会增大各照明方向之间的相位分散。", control=key+"-spacing"),
        part(r"\frac{\Theta}{\lambda}", "Angular width in wavelength units", "角宽除以波长",
             "At fixed spacing, a wider uniform strip shifts its fringes farther apart. The sinc first vanishes when q reaches one.",
             "缝间距固定时，条形光源越宽，各组条纹错开得越多。q 达到一时，sinc 首次为零。", op=r"\times")])
    return explorer(key, w("Find the first loss of fringe contrast", "找到条纹第一次消失的位置"), formula,
                    w(r"Uniform source, full angular width \(\Theta=10\,\mathrm{mrad}\), wavelength \(\lambda=550\,\mathrm{nm}\). A negative correlation shifts the fringes by half a period.",
                      r"均匀条形光源的全角宽 \(\Theta=10\,\mathrm{mrad}\)，波长 \(\lambda=550\,\mathrm{nm}\)。相关值变负时，条纹会平移半个周期。"),
                    [("spacing", w("Slit spacing", "缝间距"), "d", 0, 110, 1, 0, " μm")],
                    [("q", w("Phase spread in cycles", "相位跨度（周期）"), "0.00"),
                     ("signed", w("Signed correlation", "带符号的相关"), "1.00"),
                     ("visibility", w("Equal-beam visibility", "等强光束的可见度"), "1.00")])


def speckle_explorer():
    key = "speckle-average"
    formula = annotated("speckle-contrast", r"C=\frac{\sigma_I}{\langle I\rangle},\quad C_{\rm avg}=", [
        part("C_1", "Single-pattern contrast", "单幅图样对比度",
             "Standard deviation measures grain-to-grain brightness variation. Divide it by the mean brightness to get contrast.",
             "强度标准差衡量颗粒之间的明暗起伏，除以平均亮度便得到对比度。"),
        part(r"\frac{1}{\sqrt{N_{\rm eff}}}", "Reduction by averaging", "独立平均带来的衰减",
             "Only independent patterns supply new information. Equal weights give the strongest reduction for a fixed number of patterns.",
             "不同独立图样带来新的强度起伏，平均后它们部分抵消。图样数固定时，等权平均的降幅最大。", op=r"\times", control=key+"-weight")])
    return explorer(key, w("Mix two independent speckle patterns", "混合两幅独立的散斑图样"), formula+speckle_weights(),
                    w(r"Both patterns have the same mean brightness and \(C_1=1\). Keep the first weight at one and vary the second.",
                      r"两幅图样的平均亮度相同，且各自的 \(C_1=1\)。第一幅图样的权重固定为一，调节第二幅的权重。"),
                    [("weight", w("Second pattern weight", "第二幅图样的权重"), "w_2", 0, 1, .01, 1, "")],
                    [("effective", w("Effective patterns", "有效图样数"), "2.00"), ("contrast", w("Predicted contrast", "预测对比度"), "0.707")])


def mode_explorer():
    key = "mode-powers"
    formula = annotated("output-modes", r"I_{\rm out}(x)=\sum_m", [
        part(r"w_m", "Power in this mode", "该模式的功率",
             "Move power between the two uncorrelated modes while keeping their total power equal to one.",
             "在两个不相关模式之间重新分配功率，总功率始终为一。", control=key+"-fraction"),
        part(r"|\mathcal P\psi_m(x)|^2", "Intensity of the propagated mode", "模式传播后的强度",
             "Propagate each unit-power field to the same detector pixel and square its magnitude. Add the weighted intensities there.",
             "把每个单位功率的模式传播到同一探测像素，再取模平方，最后按功率加权求和。")])
    return explorer(key, w("Read one pixel from two modes", "用两个模式算出一个像素的读数"), formula,
                    w("With unit input power, mode 1 delivers 80% of its power to this pixel and mode 2 delivers 20%. Their cross term averages to zero.",
                      "以单位输入功率为例，模式一有 80% 的功率落在该像素，模式二有 20%。两模式之间的交叉项平均为零。"),
                    [("fraction", w("Power fraction in mode 2", "模式二的功率占比"), "w_2", 0, 1, .01, .5, "")],
                    [("first", w("Mode 1 contribution", "模式一的贡献"), "0.40"), ("second", w("Mode 2 contribution", "模式二的贡献"), "0.10"),
                     ("total", w("Detected power fraction", "像素接收的功率占比"), "0.50")])


def lab_equation():
    return annotated("lab-fringe-terms", r"I(0)=", [
        part("I_1+I_2", "Background", "背景强度", "With either beam blocked, only its partner contributes. The two single-beam readings add.",
             "轮流挡住一束光，把另外一束光的读数相加，就得到背景。", control="balance"),
        part(r"2\sqrt{I_1 I_2}\,\gamma_{\rm lab}", "Signed modulation", "带符号的调制幅度",
             "The source and exposure set the surviving modulation. A negative sign exchanges bright and dark fringes.",
             "光源和曝光共同决定剩下的调制幅度。符号变负会使明纹和暗纹互换。", op="+"),
        part(r"\cos\phi", "Phase at the centre", "中心像素的相位",
             "Change the phase and compare this pixel with the dot at the centre of the plot.",
             "改变相位，比较这个读数与条纹曲线正中央的标记点。", control="phase")])


def gaussian_envelope():
    return annotated("decay-factors", r"-\ln|g^{(1)}|=", [
        part(r"\frac{\pi^2}{4\ln 2}", "Gaussian coefficient", "高斯谱形系数",
             "This coefficient uses the full width at half maximum of the power spectrum.",
             "这里用功率谱的半高全宽表示带宽，因此得到这个系数。"),
        part(r"(\Delta\nu\,\tau)^2", "Squared phase spread", "相位分散的平方尺度",
             "Doubling bandwidth has the same effect as doubling delay. When the left side reaches one, the envelope has fallen to 1/e.",
             "频宽加倍和延迟加倍的作用相同。当等式左侧达到一时，包络降至 1/e。", op=r"\times", control="spectrum-path")])


def spectrum_probe():
    return annotated("envelope-probe", r"|g^{(1)}|=\exp[-q^2],\quad q=", [
        part(r"\Delta L", "Selected path difference", "当前光程差",
             "Move the path marker along the fringe curve. The readout follows the envelope at that point.",
             "沿条纹曲线移动光程差标记，读数就是该点的包络值。", control="spectrum-path"),
        part(r"\ell_e", "Gaussian coherence length", "高斯相干长度",
             "Widening the spectrum shortens this length. At a path difference of one coherence length the envelope is 1/e.",
             "加宽光谱会缩短这个长度。当光程差等于一个相干长度时，包络为 1/e。", op=r"\big/", control="spectrum-width")])


def measured_visibility():
    return annotated("measured-visibility", r"V=", [
        part(r"\left(I_{\max}-I_{\min}\right)", "Bright–dark difference", "亮暗之差",
             "Scan the phase to read the brightest and darkest values. Their difference is twice the fringe amplitude.",
             "扫描相位，读出最亮和最暗时的强度。两者之差等于条纹调制幅度的两倍。"),
        part(r"\left(I_{\max}+I_{\min}\right)", "Twice the background", "背景的两倍",
             "The opposite interference terms cancel in this sum, so dividing removes the overall brightness scale.",
             "相加时，符号相反的干涉项抵消。除以这个和，便消去了整体亮度的影响。", op=r"\big/")])


def gaussian_spectrum():
    return annotated("gaussian-profile", r"S_\nu(\nu)=S_\nu(\nu_0)\,e^{-4\ln 2\,u^2},\quad u=", [
        part(r"\nu-\nu_0", "Offset from the centre", "距中心频率的偏移",
             "At the centre the exponent is zero and the spectral power density is at its peak.",
             "在中心频率处，指数为零，功率谱密度达到峰值。"),
        part(r"\Delta\nu", "Full width at half maximum", "半高全宽",
             "At half a bandwidth on either side of the peak, the density is half its peak value.",
             "从峰值向任一侧走半个带宽，谱密度恰好降到峰值的一半。", op=r"\big/", control="spectrum-width")])


def lab_correlation():
    return annotated("lab-correlation", r"\gamma_{\rm lab}=", [
        part(r"|g^{(1)}(\tau)|", "Temporal envelope", "时间相干包络",
             "Delaying one beam lets different frequencies acquire different phases.", "延迟一束光，让不同频率积累不同的相位。", control="delay"),
        part(r"\gamma_{\rm s}(d)", "Angular average", "照明角度平均",
             "A uniform angular source mixes shifted fringes and can reverse their sign.", "均匀角光源叠加错位的条纹，还可能使干涉项变号。", op=r"\times", control="angle"),
        part(r"\langle\cos\delta\phi\rangle", "Phase jitter", "相位抖动",
             "Symmetric phase jitter averages the cosine over the exposure. These three factors multiply when the effects are independent.",
             "相位对称抖动时，曝光会对余弦取平均。三种效应相互独立时，才可以将这三个因子相乘。", op=r"\times", control="jitter")])


def theory_correlations(spatial=False):
    if spatial:
        formula = annotated("spatial-argument", r"\gamma_{\rm s}=\operatorname{sinc}(q),\quad q=", [
            part(r"d/\lambda", "Separation in wavelengths", "缝间距相当于几个波长",
                 "Increasing the slit spacing magnifies the phase shift caused by each direction.",
                 "缝间距越大，同一照明方向引起的两缝相位差也越大。", control="baseline"),
            part(r"\Theta", "Full angular width", "光源的全角宽",
                 "A wider angular strip produces a wider spread of fringe phases at the same spacing.",
                 "在同一缝间距下，角宽越大，各方向条纹的相位分散就越大。", op=r"\times", control="angle")])
        field, label = "spatial", w("Signed spatial correlation", "带符号的空间相关")
    else:
        formula = annotated("temporal-argument", r"|g^{(1)}|=e^{-s^2/2},\quad s=", [
            part(r"2\pi\sigma_\nu", "Angular-frequency spread", "角频率的标准差",
                 "This measures how far the rotation rates spread across the Gaussian spectrum.",
                 "这个量描述高斯光谱中，各频率分量的相位转速分散了多少。", control="bandwidth"),
            part(r"\tau", "Time delay", "时间延迟",
                 "The spread in rotation rates accumulates over this delay. Their product is the phase standard deviation in radians.",
                 "转速差在延迟期间积累，两者乘积就是以弧度表示的相位标准差。", op=r"\times", control="delay")])
        field, label = "temporal", w("Temporal envelope", "时间相干包络")
    return formula + f'<p><span>{label}</span> · <output class="eq-lab-value" data-lab-readout="{field}">1.000</output></p>'
