"""Reviewed bilingual film companions, following the published narration order.

Times are approximate chapter/segment starts, rounded down from audio/timing.json.
These editorial companions intentionally include qualifications the short films omit.
They do not require the private film-production source to build the public course.
"""


import e04_equations as eqs
from course_math import display
from e04_math import spectrum_steps, spectrum_width


def tr(en, zh):
    return {"en": en, "zh": zh}


def step(at, title_en, title_zh, text_en, text_zh, detail=None):
    return dict(at=at, title=tr(title_en, title_zh), text=tr(text_en, text_zh), detail=detail)


def p(en, zh):
    return dict(kind="p", text=tr(en, zh))


def eq(text):
    return dict(kind="equation", text=text)


def bridge(id, at, title_en, title_zh, *blocks, demo=False):
    return dict(id=id, at=at, title=tr(title_en, title_zh), blocks=blocks, demo=demo)


GUIDES = {}

GUIDES["E01"] = dict(
    question=tr("How can a field on one plane determine the diffraction pattern on another?", "只知道一个平面上的光场，怎样算出另一个平面上的衍射图样？"),
    steps=[
        step(0, "Start with the pattern we want to predict", "从待预测的衍射图样出发", "A slit produces bright and dark bands. Predicting them requires the field, including phase, rather than a picture of its brightness alone.", "狭缝产生明暗条纹。要预测条纹，需要包含相位的光场，只有亮度图还不够。"),
        step(23, "Encode phase as a rotating arrow", "用旋转的箭头表示相位", "Wavelength fixes k = 2π/λ. Complex exponentials turn a phase advance into multiplication, making propagation easier to express.", "波长确定 k = 2π/λ。复指数把相位推进写成乘法，为描述传播做好准备。"),
        step(87, "Find which directions the wave equation permits", "用波动方程筛选允许的方向", "Substitute a plane wave into Helmholtz: kx² + kz² = k². Once the transverse frequency kx is known, the forward kz is fixed.", "把平面波代入亥姆霍兹方程，得到 kx² + kz² = k²。横向频率 kx 一旦确定，向前传播的 kz 就确定了。"),
        step(132, "Decompose the field into these simple waves", "把光场分解成简单的平面波", "Linearity allows solutions to be added. The Fourier transform finds how much of each transverse plane wave is present in the input.", "线性允许解相加。傅里叶变换给出输入光场中每个横向平面波分量的权重。", "basis"),
        step(176, "Propagate each component independently", "让每个分量独立传播", "A plane wave keeps its transverse shape and gains exp(ikz z). Changing to this basis makes propagation diagonal; the inverse transform adds the advanced waves back together.", "平面波保持横向形状，只乘上 exp(ikz z)。在这个基底中传播算子是对角的；逆变换再把推进后的分量叠加起来。", "basis"),
        step(215, "Handle the components outside the k-circle", "处理 k 圆之外的分量", "For |kx| > k, kz is imaginary. The outgoing solution decays with distance, so very fine spatial structure is rapidly lost away from the object.", "当 |kx| > k 时，kz 为虚数。满足向外传播条件的解随距离衰减，因此很细的空间结构离开物体后会迅速减弱。", "evanescent"),
        step(240, "Turn the diagonal operator into an FFT recipe", "把对角算子变成 FFT 算法", "FFT → multiply by the transfer function → inverse FFT. Sampling and padding now decide whether the numerical field faithfully represents the continuous one.", "FFT → 乘传播传递函数 → 逆 FFT。接下来，采样与补零决定离散计算能否忠实表示连续光场。", "sampling"),
        step(287, "State what “exact” means", "明确“精确”的适用范围", "The continuous propagator solves the homogeneous scalar Helmholtz equation without a small-angle approximation. A finite FFT still has numerical errors, and vector or material effects require a richer model.", "连续传播算子无需小角近似即可求解均匀介质中的标量亥姆霍兹方程。有限 FFT 仍有数值误差；矢量效应或材料结构需要更完整的模型。"),
    ],
    bridges=[
        bridge("basis", 152, "Why does a Fourier transform turn positions into directions?", "为什么傅里叶变换能把“位置”变成“方向”？",
            p("At z = 0, the function exp(ikx x) is a transverse phase pattern. Extending it into space as exp[i(kx x + kz z)] makes a plane wave. Its wavefront normal points along (kx, kz), so kx/k = sin θ. The transform is therefore a list of complex amplitudes indexed by propagation direction, with additional evanescent components outside |kx| ≤ k.", "在 z = 0 上，exp(ikx x) 是横向相位图样。把它延伸为 exp[i(kx x + kz z)]，就得到平面波。波前法线沿 (kx, kz)，因此 kx/k = sin θ。傅里叶变换便成了按传播方向排列的复振幅列表，外加 |kx| > k 的倏逝分量。"),
            eq("Ũ(kx) = ∫ U(x,0)e^(−ikx x) dx\nU(x,z) = ℱ⁻¹{Ũ(kx)e^(ikz z)}"),
            p("The coefficients are amplitudes with phases; their squared magnitudes alone cannot reconstruct U. Plane waves are useful because each is an eigenfunction of propagation in a uniform medium, not because the physical beam consists of isolated rays.", "这些系数包含振幅和相位，仅靠模平方不能重建 U。平面波之所以好用，是因为它们是均匀介质传播算子的本征函数，并不意味着实际光束由彼此隔离的光线组成。")),
        bridge("evanescent", 215, "Why choose decay, and does every evanescent wave die within one wavelength?", "为什么选衰减解？所有倏逝波都在一个波长内消失吗？",
            eq("kz = iα,   α = √(kx² − k²) > 0\ne^(ikz z) = e^(−αz),   decay length = 1/α"),
            p("For an outgoing field in the source-free half-space z > 0, choose the branch that stays bounded away from the source. The other branch grows without bound. The decay length depends on kx: just above the cutoff it can be much longer than λ; far above it, much shorter. The film’s wavelength-scale description is a useful scale estimate, not a universal bound.", "对 z > 0 无源半空间中的向外场，要选远离源时保持有界的分支，另一个分支会无限增长。衰减长度取决于 kx：刚超过截止时可以远大于 λ，远超截止时则远小于 λ。视频中的“波长量级”是尺度提示，并非普遍上限。"),
            p("The sampling condition also depends on the frequencies you need. To represent transverse frequencies up to kx,max, require Δx < π/kx,max. Resolving evanescent detail can therefore demand spacing finer than λ/2.", "采样条件同样取决于要保留的频率。若需表示到 kx,max，必须满足 Δx < π/kx,max，因此解析倏逝细节可能需要比 λ/2 更细的采样。")),
        bridge("sampling", 264, "Why do padding and propagation distance matter if the formula is exact?", "公式已经精确，为什么还要考虑补零和传播距离？",
            p("A discrete Fourier transform treats the sampled window as one period of an endlessly repeated field. A diffracting beam that leaves one edge can reappear at the opposite edge. Padding gives the beam more empty space before those periodic copies overlap; it does not restore frequencies lost by coarse sampling.", "离散傅里叶变换把采样窗口看作无限周期场的一个周期。衍射光束离开一侧后可能从另一侧卷回。补零为光束留出更多空白区域，推迟周期副本的重叠；它不会恢复粗采样丢掉的频率。"),
            p("Longer propagation also makes the transfer-function phase vary more rapidly across frequency samples. Check convergence by enlarging the window and refining the grid independently. The paraxial sampling crossover discussed in E02 is a guide for choosing a propagator, not proof that every angular-spectrum computation below it is accurate.", "传播距离增大，还会让传递函数的相位在频率采样点之间变化更快。应分别扩大窗口、加密网格来检查收敛。E02 的近轴采样交叉距离可帮助选择传播算法，但不能保证其下方的所有角谱计算都准确。")),
    ],
)

GUIDES["E02"] = dict(
    question=tr("Why can a lens reveal a field’s Fourier spectrum just one focal length away?", "为什么透镜能在一个焦距之外直接呈现光场的傅里叶谱？"),
    steps=[
        step(0, "Ask why an F turns into fringes", "从字母 F 变成条纹说起", "The far-field pattern differs from the object. E01 supplies the explanation’s starting point: each spatial frequency corresponds to a plane-wave direction.", "远场图样与物体形状不同。E01 给出理解它的起点：每个空间频率对应一个平面波方向。"),
        step(24, "Map directions to positions in the far field", "在远场把方向映射成位置", "At sufficiently large distance, the angular distribution becomes a spatial pattern. The Fraunhofer condition makes the input’s quadratic phase negligible.", "距离足够远时，角分布转化为空间图样。夫琅禾费条件保证输入端的二次相位可以忽略。"),
        step(71, "Expose the Fourier kernel inside the path length", "从光程展开式里找出傅里叶核", "Expanding (x − x′)² separates an output phase, the Fourier cross term, and an input chirp. That last term explains why the nearby pattern is not yet the simple Fourier transform.", "展开 (x − x′)²，得到输出端相位、傅里叶交叉项和输入端啁啾。最后一项说明：近处图样为什么还不是简单的傅里叶变换。", "chirp"),
        step(120, "Use the lens to cancel the unwanted chirp", "用透镜抵消多余的啁啾", "A quadratic lens phase cancels the input chirp at z = f. Directions are sorted into focal-plane positions, bringing the far-field operation onto a table.", "在 z = f 处，透镜的二次相位抵消输入啁啾。不同方向落在焦平面的不同位置，把远场操作搬到了光学平台上。", "chirp"),
        step(168, "Transform twice, then edit the middle plane", "连续变换两次，并编辑中间平面", "A second lens produces an inverted image. A mask between the lenses changes chosen frequencies before they recombine, giving low-pass or high-pass filtering.", "第二片透镜产生倒像。两片透镜之间的掩模在频率重新叠加之前修改指定分量，实现低通或高通滤波。", "twice"),
        step(200, "Convert weak phase into visible brightness", "把微弱相位转成可见亮度", "A transparent object changes phase more than amplitude. Shifting the unscattered reference at the Fourier-plane centre makes that weak phase interfere as a first-order intensity change.", "透明物体主要改变相位而不是振幅。移动傅里叶平面中心未散射参考光的相位，就能把微弱相位转成一阶的强度变化。", "contrast"),
        step(233, "Choose the numerical propagator by its sampling", "根据采样条件选择数值传播算法", "Angular spectrum, Fresnel, and Fraunhofer share Fourier structure but use different approximations and grids. Chirp sampling, output spacing, and aperture size decide which is reliable.", "角谱法、菲涅耳法和夫琅禾费法都使用傅里叶结构，但近似条件与网格不同。啁啾采样、输出间距和孔径大小共同决定可靠性。"),
        step(284, "Carry the finite pupil into the next question", "把有限孔径带入下一个问题", "A real lens accepts only a finite range of directions. That missing portion of the spectrum leads directly to the blur and resolution limits in E03.", "真实透镜只能接收有限范围的方向。被截去的频谱直接引出 E03 的模糊与分辨率限制。"),
    ],
    bridges=[
        bridge("chirp", 78, "Which phase does the lens cancel, and what does the camera measure?", "透镜究竟抵消哪个相位？相机测到的又是什么？",
            eq("(x − x′)² = x² − 2xx′ + x′²\nU(x,z) ∝ e^(ikx²/2z) ∫ U₀(x′) e^(ikx′²/2z) e^(−ikxx′/z) dx′"),
            p("The last factor is the Fourier kernel. With the object just before the thin lens, multiply U₀ by exp(−ikx′²/2f). At z = f this cancels the input quadratic factor. An output quadratic phase remains, but its magnitude is one, so the camera records the squared magnitude of the Fourier transform.", "最后一个因子就是傅里叶核。若物体紧贴薄透镜前方，U₀ 先乘 exp(−ikx′²/2f)，在 z = f 时恰好抵消输入端二次因子。输出端仍有二次相位，但它的模为一，因此相机记录的是傅里叶变换的模平方。"),
            p("Putting the input and output in the front and back focal planes removes that residual quadratic phase, up to overall factors. This is exact within the ideal thin-lens, paraxial model. The linear mapping is x ≈ f kx/k; high-angle systems require a more careful lens model.", "把输入、输出分别放在前、后焦平面，还能消除剩余二次相位，只留下整体因子。这里的精确性限于理想薄透镜和近轴模型。线性映射为 x ≈ f kx/k；大角度系统需要更细致的透镜模型。")),
        bridge("twice", 175, "Why do two Fourier transforms invert the image?", "为什么两次傅里叶变换会得到倒像？",
            p("Using the same sign in both transform kernels reverses the coordinate. The inverse transform would use the opposite sign. Two ordinary lenses implement the same transform convention, so an equal-focal-length 4f system maps x to −x, with overall amplitude and phase factors.", "连续两次使用同号的变换核，会把坐标翻转；逆变换则应使用相反符号。两片普通透镜实施的是同一符号约定下的变换，因此等焦距 4f 系统把 x 映成 −x，另带整体振幅和相位因子。"),
            eq("ℱ{ℱ{U}}(x) ∝ U(−x)\nUout(x) ∝ ℱ{M(kx) · ℱ{Uin}}(x)"),
            p("A central pinhole removes high spatial frequencies from the field, broadening sharp features. Blocking the centre removes slowly varying components and emphasizes edges. These are coherent field operations; taking intensity comes after the fields recombine.", "中心针孔去掉光场的高空间频率，使锐利结构变宽；挡住中心则去掉缓慢变化分量，突出边缘。这些操作针对相干光场，必须先把场重新叠加，再求强度。")),
        bridge("contrast", 200, "How can a quarter-wave phase shift reveal a transparent object?", "四分之一波的相移为什么能显出透明物体？",
            eq("U ≈ 1 + iφ,   |U|² ≈ 1 + O(φ²)\nUafter ≈ i + iφ = i(1 + φ),   |Uafter|² ≈ 1 + 2φ"),
            p("For a weak, real phase φ, the object adds a small field perpendicular to the strong unscattered field. Their first-order intensity cross term is initially zero. Delaying the unscattered field by π/2 rotates that strong reference into alignment with the small field, making the cross term linear in φ. The opposite shift reverses the contrast.", "对较弱的实相位 φ，物体增加的小场与强未散射场正交，原先的一阶强度交叉项为零。把未散射场延迟 π/2，就把强参考转到与小场同向，使交叉项对 φ 呈线性；反向相移则会反转对比度。"),
            p("This sketch assumes weak phase and a phase plate that separates the reference from the scattered spectrum. A finite phase ring, extended illumination, and strong phase objects introduce effects such as halos; the two-arrow picture is the mechanism, not a complete microscope model.", "这个推导假设相位较弱，且相位板能把参考光与散射频谱分开。有限相位环、扩展光源和强相位物体会产生光晕等效应；两个箭头解释的是机制，而不是完整的显微镜模型。")),
    ],
)

GUIDES["E03"] = dict(
    question=tr("Why does a perfect lens blur, and which missing details can computation recover?", "为什么完美透镜也会模糊？计算究竟能恢复哪些细节？"),
    steps=[
        step(0, "A point object becomes a finite spot", "点状物体变成有限大小的光斑", "Tiny emitting beads remain blurred even with an ideal lens. The task is to identify the physical origin of that blur, not a manufacturing defect.", "即使用理想透镜，微小发光珠也会呈现模糊。我们要寻找这种模糊的物理来源，而不是加工缺陷。"),
        step(25, "Build the image from point responses", "用点响应构建图像", "Independent emitters contribute shifted intensity PSFs. Their sum is a convolution, whose Fourier transform turns blur into frequency-by-frequency multiplication.", "独立发光点各自贡献平移后的强度 PSF，相加便是卷积。傅里叶变换把模糊变成对每个频率分别相乘。", "field-intensity"),
        step(80, "Derive the PSF from the finite pupil", "从有限光瞳推导 PSF", "The pupil accepts only some plane-wave directions. Summing that limited field spectrum gives a finite amplitude spot; squaring it gives the intensity PSF.", "光瞳只接收一部分平面波方向。有限场频谱的叠加产生有宽度的振幅光斑，取模平方后才得到强度 PSF。", "field-intensity"),
        step(140, "Use a grating to ask which detail survives", "用光栅判断哪些细节能够保留", "A stripe pattern needs collected diffraction orders to interfere. Tilting illumination can place two orders at opposite pupil edges, extending the accessible object frequencies.", "条纹图样需要被收集的衍射级次发生干涉。倾斜照明可把两个级次放在光瞳相对的两边，扩大可访问的物体频率范围。", "cutoffs"),
        step(190, "Separate coherent and incoherent transfer", "区分相干与非相干传递", "Coherent imaging filters a field by the pupil. Incoherent imaging filters object intensity by the OTF, a pupil autocorrelation; its wider support has declining contrast.", "相干成像由光瞳过滤光场；非相干成像由 OTF 过滤物体强度。OTF 是光瞳的自相关，支撑范围更宽，但对比度逐渐下降。", "cutoffs"),
        step(236, "Try inversion and encounter noise", "尝试反演，并遇到噪声", "Dividing by a small OTF amplifies measurement noise. Regularization stabilizes frequencies that carry useful evidence, but a zero transfer value leaves a true measurement null space.", "除以很小的 OTF 会放大测量噪声。正则化能稳定仍有有效信息的频率，但传递值为零的部分构成真正的测量零空间。", "inverse"),
        step(282, "Keep the assumptions attached to the limit", "把分辨率极限与其假设放在一起", "The PSF-convolution picture assumes a locally shift-invariant system. Resolution also depends on illumination, contrast, noise, and the criterion used; E04 explains the coherence distinction behind the two imaging models.", "PSF 卷积图像假设系统在局部具有平移不变性。分辨率还取决于照明、对比度、噪声和判据；E04 会解释两类成像模型背后的相干性区别。"),
    ],
    bridges=[
        bridge("field-intensity", 118, "Is the Fourier transform of the pupil already the PSF?", "光瞳的傅里叶变换已经是 PSF 了吗？",
            eq("hA = ℱ⁻¹{P},   hI = |hA|²\ncoherent: I = |hA ∗ Uobject|²\nincoherent: I = hI ∗ O"),
            p("The pupil P acts on field amplitudes. Its inverse transform gives the amplitude impulse response hA. The intensity PSF hI is its squared magnitude. For mutually incoherent emitters, cross terms average away and the object intensity O can be convolved with hI. For coherent illumination, convolve the complex field first, then square.", "光瞳 P 作用于场振幅，其逆变换给出振幅脉冲响应 hA；强度 PSF hI 是 hA 的模平方。对互不相干的发光点，交叉项平均消失，因而物体强度 O 可以直接与 hI 卷积。相干照明则必须先对复光场做卷积，再取模平方。"),
            p("A clear circular pupil produces an Airy intensity pattern. Its first dark-ring radius is 0.61λ₀/NA, with NA = n sin θmax and λ₀ the vacuum wavelength. A slit or a 1D model has a different PSF shape and numerical constants.", "无像差圆形光瞳产生艾里强度图样，第一暗环半径为 0.61λ₀/NA，其中 NA = n sin θmax，λ₀ 是真空波长。狭缝或一维模型具有不同的 PSF 形状和数值系数。")),
        bridge("cutoffs", 205, "Why does the incoherent cutoff double, and is that the same as Rayleigh resolution?", "为什么非相干截止频率翻倍？它等于瑞利分辨率吗？",
            eq("fc,coherent = NA/λ₀\nOTF(f) ∝ ∫ P(q + f)P*(q) dq\nfc,incoherent = 2NA/λ₀"),
            p("Use spatial frequency f in cycles per unit length here. If the pupil extends from −fc to +fc, two shifted copies can still overlap for shifts as large as 2fc. This difference-frequency support is why the incoherent OTF reaches twice as far. The overlap shrinks near the edge, so detectable contrast can disappear well before the mathematical cutoff.", "这里用每单位长度的周期数 f 表示空间频率。若光瞳范围是 −fc 到 +fc，两份平移光瞳在位移达到 2fc 之前仍可能重叠。这个差频范围使非相干 OTF 延伸到两倍截止频率；但边缘处重叠很小，可检测对比度可能早在数学截止之前就消失。"),
            p("The period λ₀/(2NA) describes the edge of this frequency support. Rayleigh’s 0.61λ₀/NA describes two equal, incoherent point sources for a circular pupil. These answer different questions. Oblique coherent illumination can shift which object frequencies enter the pupil, but it does not turn the coherent field transfer function into the incoherent OTF.", "周期 λ₀/(2NA) 描述这一频率支撑的边界；瑞利的 0.61λ₀/NA 描述圆形光瞳下两个等亮、非相干点源的间距判据。它们回答不同的问题。斜入射相干照明会移动进入光瞳的物体频率范围，但不会把相干场传递函数变成非相干 OTF。")),
        bridge("inverse", 245, "Why can sharpening recover some blur but not the missing band?", "为什么锐化能挽回一些模糊，却不能恢复完全缺失的频带？",
            eq("Y(f) = H(f)O(f) + N(f)\nÔ(f) = [H*(f) / (|H(f)|² + K(f))] Y(f)"),
            p("Where H is small, direct division also divides the noise by a small number. The Wiener form above uses a noise-to-signal power ratio K to trade inverse gain for stability. It estimates information supported by the measurement and a statistical model; it does not measure new frequencies.", "H 很小时，直接相除也会把噪声除以一个小数。上面的维纳形式用噪声与信号功率之比 K，在逆增益和稳定性之间折中。它依据测量与统计模型作估计，不会测到新的频率。"),
            p("If H = 0, many objects differing only in that band produce the same data. A prior can choose one plausible object, and additional measurements can constrain the ambiguity. Distinguish such inference from uniquely recovering a detail present in this one image.", "若 H = 0，许多只在该频带不同的物体会给出同样的数据。先验可以选择一个合理的物体，额外测量可以缩小歧义。这样的推断应与从单张图像中唯一恢复已记录的细节区分开。")),
    ],
)

GUIDES["E04"] = dict(
    question=tr("When do interference terms survive a camera exposure, and what sets their range?", "干涉项什么时候能在相机曝光后保留下来？它的范围由什么决定？"),
    steps=[
        step(0, "Compare laser speckle with smooth LED illumination", "比较激光散斑与平滑的 LED 照明", "Both sources obey wave superposition. Their different patterns ask us to examine which phase correlations survive measurement.", "两种光源都遵循波的叠加。图样不同，提示我们检查测量后还保留了哪些相位关联。"),
        step(19, "Locate interference in the intensity cross term", "在强度交叉项中找到干涉", "Add the complex fields, square, then average over exposure. A stable relative phase preserves fringes; fluctuating relative phases can cancel their average.", "先加复光场，再取模平方，最后在曝光时间上平均。稳定的相对相位保留条纹，变化的相对相位则可能使平均条纹相互抵消。", "averaging"),
        step(68, "Delay one copy: spectrum sets temporal coherence", "延迟一份光场：光谱决定时间相干性", "Each frequency interferes with its own delayed copy. Their phase advances differ, so a broad spectrum loses net fringe contrast at a smaller path difference.", "每个频率都与自身的延迟副本干涉。不同频率的相位推进不同，因此宽光谱在较小的光程差处就会失去总条纹对比度。", "spectrum"),
        step(108, "Separate two points: source size sets spatial coherence", "比较两个位置：光源尺寸决定空间相干性", "Different source directions shift the two-slit fringes sideways. Independent source points add shifted intensity patterns, progressively filling each other’s dark bands.", "不同光源方向让双缝条纹横向移动。独立源点贡献的平移强度图样相加，逐渐填平彼此的暗纹。", "spatial"),
        step(165, "Use fixed random phases to explain speckle", "用固定的随机相位解释散斑", "A rough surface makes many paths interfere differently at each pixel. Spatial randomness can produce a stable granular pattern; averaging independent patterns reduces its contrast.", "粗糙表面使许多路径在不同像素处以不同方式干涉。空间随机性可以产生稳定颗粒图样；平均独立图样才会降低其对比度。", "speckle"),
        step(202, "Store all pairwise correlations in J", "用 J 保存所有两点关联", "Intensity alone does not predict interference between different points. Mutual intensity records these correlations, and its eigenmodes provide a compact propagation basis.", "只有强度不足以预测不同点之间的干涉。互强度记录这些关联，其本征模式给出紧凑的传播基底。", "modes"),
        step(248, "Choose what to add in a simulation", "选择仿真中应该相加的量", "For one coherent mode, propagate the field and square. For uncorrelated modes, propagate each field, then add their weighted intensities. Source-angle and wavelength averaging explain the smooth but blurred LED result.", "单个相干模式先传播场再取模平方；不相关模式则各自传播场，再把加权强度相加。源角度与波长平均解释了 LED 结果为什么平滑却模糊。", "modes"),
        step(283, "Carry the cross term into phase measurement", "把交叉项带入相位测量", "A stable reference preserves the phase-dependent cross term. E05 uses that term to encode information a direct intensity image would lose.", "稳定参考光能够保留依赖相位的交叉项。E05 将用它记录直接强度图像会丢掉的信息。"),
    ],
    bridges=[
        bridge("spectrum", 68, "How does a spectral width become a coherence length?", "光谱宽度怎么就变成了相干长度？",
            dict(kind="math", html=spectrum_steps() + spectrum_width()), demo=True),
        bridge("averaging", 34, "Do incoherent fields stop adding?", "不相干时，光场就不再相加了吗？",
            dict(kind="math", html=eqs.camera("averaging-terms") + eqs.normalized_correlation("averaging-normalization") + eqs.visibility("averaging-visibility")),
            p(r"Fields always superpose. The question is whether their cross term survives averaging over the measurement. Uncorrelated relative phases give \(\Gamma_{12}=0\) in the statistical limit, so the measured intensities add. A finite exposure can leave residual fluctuations.", r"光场始终叠加。区别在于交叉项能否在测量平均后保留。不相关的相对相位在统计极限下给出 \(\Gamma_{12}=0\)，于是测得的强度相加；有限曝光仍可能留下残余涨落。"),
            p(r"Even perfect coherence does not guarantee unit visibility: unequal beam powers or mismatched polarization reduce contrast. The formula assumes a phase scan with fixed arm intensities and matched polarization. Therefore weak fringes alone do not tell you which kind of coherence was lost.", r"即使完全相干，也不保证可见度等于一：功率不平衡或偏振不匹配都会降低对比度。该公式假设扫描相位时两臂强度固定、偏振匹配。因此仅凭条纹很弱，还不能判断损失的是哪一种相干性。")),
        bridge("spatial", 116, "Why can a pinhole restore fringes without narrowing the spectrum?", "针孔没有缩窄光谱，为什么也能恢复条纹？",
            dict(kind="math", html=display(r"\Delta\phi(\theta)\simeq 2\pi d\theta/\lambda") + eqs.spatial_integral() + eqs.uniform_strip()),
            p(r"For slit separation \(d\), a small source angle \(\theta\) gives a relative phase proportional to \(d\theta\). The angular brightness density \(B(\theta)\) sets the weight of each shifted fringe pattern. Summing independent source points averages these different phase offsets. A pinhole reduces the angular spread, making the patterns agree across a larger slit separation, while also discarding power.", r"对间距为 \(d\) 的双缝，小源角 \(\theta\) 产生与 \(d\theta\) 成正比的相对相位。每个源点形成一套平移条纹，其权重由单位角度的亮度 \(B(\theta)\) 决定。独立源点相加时，不同相位偏移会被平均。针孔缩小角度分布，使条纹在更大的缝间距下仍能对齐，同时也损失光功率。"),
            p(r"This is spatial coherence, a correlation between positions; temporal coherence compares delayed copies. A narrow spectral filter primarily improves the latter, and a small angular source primarily improves the former. For a uniform angular strip of full width \(\Theta\), \(\gamma_{\rm s}(d)=\operatorname{sinc}(d\Theta/\lambda)\), with its first zero at \(d\Theta=\lambda\). Other source shapes have different zeros or no finite zero.", r"这是不同位置之间的空间相干性；时间相干性比较的是延迟副本。窄光谱滤波主要改善后者，小角度光源主要改善前者。对全角宽 \(\Theta\) 的均匀条形源，\(\gamma_{\rm s}(d)=\operatorname{sinc}(d\Theta/\lambda)\)，第一零点在 \(d\Theta=\lambda\)；其他源形状会有不同零点，或者没有有限零点。")),
        bridge("speckle", 169, "How can random phases make a stable speckle pattern?", "随机相位怎么还能形成稳定散斑？",
            p(r"Random across space does not mean fluctuating during exposure. A stationary rough wall illuminated coherently can give each optical path a complicated but fixed phase. Their sum produces a fixed speckle pattern. Averaging repeated copies of that same pattern leaves it unchanged.", r"空间上的随机不等于曝光期间不断变化。相干光照射静止粗糙墙面时，各路径的相位可以复杂却固定；它们叠加出固定的散斑。反复平均同一图样不会让它变平滑。"),
            dict(kind="math", html=eqs.speckle_explorer()),
            p(r"\(C=1\) is the ideal fully developed, resolved, single-polarization speckle limit. Adding N independent, equal-mean patterns makes the variance grow like N but the mean like N, giving \(1/\sqrt{N}\). Unequal weights replace N by \(N_{\rm eff}\); correlation, pixel averaging, and polarization change the result. Different colours or source points help only to the extent that they produce different patterns.", r"\(C=1\) 对应充分发展、被空间分辨、单偏振的理想散斑极限。N 个独立、等均值图样相加，方差按 N 增长、均值也按 N 增长，因此对比度变为 \(1/\sqrt{N}\)。权重不等时要用 \(N_{\rm eff}\) 替代 N；图样相关、像素平均和偏振也会改变结果。不同颜色或源点只有在产生不同图样时才有助于去散斑。")),
        bridge("modes", 209, "Why does diagonalizing mutual intensity let us add mode intensities?", "为什么对互强度做本征分解后，就可以把模式强度相加？",
            dict(kind="math", html=display(r"J(x_1,x_2)=\langle U(x_1)U^*(x_2)\rangle") + eqs.modes() + eqs.mode_explorer()),
            p(r"J is Hermitian and positive semidefinite, so its eigenvalues \(w_m\) are nonnegative. Expanding each realization in the orthonormal eigenmodes gives random coefficients whose cross-correlations vanish. After linear propagation \(\mathcal P\), that same absence of cross terms lets us add the weighted mode intensities.", r"J 是厄米半正定算子，因此本征值 \(w_m\) 非负。将每个场实现展开到正交本征模式上，所得随机系数之间的交叉关联为零。经过线性传播 \(\mathcal P\) 后，交叉项仍在平均中消失，因此可以把加权模式强度相加。"),
            p(r"Uncorrelated is the property needed here; statistical independence is a stronger claim. A rank-one J needs one spatial mode, which approximates an ideal single-mode laser but not every laser. The number of useful modes depends on the full correlation function and the accuracy required. Broadband propagation may also need wavelength integration.", r"这里需要的是“不相关”；统计独立是更强的条件。秩为一的 J 只需一个空间模式，可近似理想单模激光，但不适用于所有激光器。所需模式数取决于完整相关函数和精度要求，宽带传播还可能需要对波长积分。")),
    ],
    sources=[dict(title=tr("BYU · Physics of Light and Optics, chapter 8", "BYU ·《Physics of Light and Optics》第 8 章"), url="https://optics.byu.edu/docs/opticsbook.pdf#page=211")],
)

GUIDES["E05"] = dict(
    question=tr("How can intensity measurements reveal, or help design, a complex field?", "强度测量怎样揭示复光场，又怎样帮助设计复光场？"),
    steps=[
        step(0, "Identify the missing variable", "找出丢失的变量", "A transparent cell can change phase while barely changing intensity. A direct image therefore leaves many different complex fields compatible with the same measurement.", "透明细胞可以显著改变相位，却几乎不改变强度。因此同一张直接图像可以对应许多不同的复光场。"),
        step(58, "Make phase interfere with a known reference", "让相位与已知参考光发生干涉", "The cross terms in |U + R|² depend on U’s phase relative to R. Holography converts that relative phase into intensity modulation the detector can record.", "|U + R|² 的交叉项依赖 U 相对于 R 的相位。全息把这种相对相位转成探测器能够记录的强度调制。", "reference"),
        step(92, "Tilt the reference to separate the terms", "倾斜参考光以分离各项", "A reference tilt supplies a spatial carrier. It shifts the two conjugate cross terms to opposite sides of the Fourier spectrum, away from the central intensity terms.", "参考光倾斜提供空间载频，把两个互为共轭的交叉项移到傅里叶谱的两侧，远离中心强度项。", "sidebands"),
        step(108, "Crop, demodulate, and refocus", "截取边带、解调，再重新聚焦", "Isolating one sideband recovers a complex field relative to the reference. With amplitude and phase available, E01’s propagation can refocus it numerically.", "隔离一个边带便可恢复相对于参考光的复光场。有了振幅和相位，就能用 E01 的传播方法进行数值重聚焦。", "sidebands"),
        step(155, "Replace the reference with constraints", "用约束替代参考光", "Without a reference, known amplitudes or supports in multiple planes constrain the missing phase. Gerchberg–Saxton alternates propagation with amplitude replacement.", "没有参考光时，可以用多个平面中的已知振幅或支撑约束缺失相位。Gerchberg–Saxton 算法交替进行传播与振幅替换。", "constraints"),
        step(215, "Use the same loop to design a phase mask", "用同一循环设计相位掩模", "Replace a measured far-field amplitude by a desired one, and constrain the input amplitude. The resulting phase mask redistributes light toward the target, with feasibility and speckle limitations.", "把实测远场振幅换成目标振幅，同时约束输入振幅，得到的相位掩模会把光重新分配到目标位置，但仍受可实现性和散斑限制。", "constraints"),
        step(249, "Check the two different failure modes", "检查两种不同的失效方式", "Holography can fail when sidebands overlap or fringes are undersampled. Iterative retrieval can stagnate or fit an ambiguous solution even when the measured amplitudes agree.", "全息会因边带重叠或条纹欠采样而失败。迭代相位恢复即使匹配了实测振幅，也可能停滞或得到有歧义的解。"),
        step(283, "Connect measurement to fabrication", "从测量走向制造", "Interference and constraints give two routes to phase. Once a numerical phase profile is designed, E06 asks how a real optical element can implement it.", "干涉与约束提供两条获取相位的路径。设计出数值相位分布后，E06 将讨论如何用真实光学元件实现它。"),
    ],
    bridges=[
        bridge("reference", 58, "How can a slow detector measure an optical phase?", "慢探测器怎么能测光学相位？",
            eq("I = |U|² + |R|² + UR* + U*R"),
            p("The detector need not follow the optical carrier. If U and R have a stable relative phase, their common fast oscillation cancels in the cross term after optical-cycle averaging. Changing U’s phase relative to R changes the recorded brightness. An unknown phase common to both beams remains invisible.", "探测器不必跟踪光学载波。若 U 与 R 的相对相位稳定，按光学周期平均后，它们共同的快速振荡在交叉项中消去。改变 U 相对于 R 的相位，会改变记录的亮度；两束光共有的未知相位仍不可见。"),
            p("A single on-axis intensity value is not enough to determine both amplitude and phase. Off-axis holography adds a spatial carrier and a bandwidth constraint; phase-shifting holography instead takes several known reference phases. Coherence, polarization overlap, and reference calibration determine whether the cross term can be used quantitatively.", "一个同轴强度值不足以同时确定振幅和相位。离轴全息增加空间载频与带宽约束；相移全息则测量多个已知参考相位。相干性、偏振重叠和参考校准决定交叉项能否用于定量恢复。")),
        bridge("sidebands", 122, "Where does the “three times the bandwidth” rule come from?", "“载频至少是物体带宽的三倍”从哪里来？",
            eq("object support: |f| ≤ B\n|U|² support: |f| ≤ 2B\nsideband support: fc − B … fc + B\nseparation: fc − B > 2B; sampling: fc + B < fNyquist"),
            p("Here B is a one-sided object-field bandwidth, not the full width 2B. Squaring the field makes a difference-frequency spectrum extending to ±2B. With an ideal plane reference, each cross-term island has half-width B and is centred at ±fc. Avoiding the central island requires fc > 3B; retaining the outer edge requires fc + B below the camera’s Nyquist frequency.", "这里 B 指物体场的单边带宽，不是全宽 2B。场取模平方后产生差频谱，可延伸至 ±2B。理想平面参考下，每个交叉项边带的半宽为 B，中心位于 ±fc。避开中心谱要求 fc > 3B，保留外侧边缘又要求 fc + B 小于相机的奈奎斯特频率。"),
            p("This is a conservative 1D support argument along the carrier direction. Real 2D spectra and nonuniform references need their actual supports checked. After cropping, shift the carrier back to zero and account for the known reference amplitude and phase; one sideband contains U times the conjugate reference, while the other contains its conjugate twin.", "这是沿载频方向的一维保守支撑分析。真实二维频谱和非均匀参考需要检查实际支撑。截取后应把载频移回零，并补偿已知参考的振幅与相位；一个边带包含 U 乘参考的共轭，另一个则包含它的共轭孪生项。")),
        bridge("constraints", 175, "Why can alternating constraints work without guaranteeing the true phase?", "为什么交替施加约束可能有效，却不保证得到真实相位？",
            eq("U ← Aknown · exp[i arg(U)]\nŨ ← Bknown · exp[i arg(Ũ)]"),
            p("Each amplitude replacement enforces one measurement while retaining the current phase guess. Propagating between planes lets the other constraint change that phase indirectly. A fixed point can satisfy both amplitude constraints, but the constraint sets are nonconvex; stagnation and multiple solutions are possible.", "每次振幅替换在保留当前相位猜测的同时，强制满足一项测量。平面之间的传播让另一项约束间接改变相位。固定点可能同时满足两处振幅约束，但约束集合是非凸的，因此可能停滞或存在多个解。"),
            p("Fourier magnitude alone is unchanged by global phase, translation, and conjugate inversion. Known support can remove some of these freedoms, but not the unobservable global phase or every possible ambiguity. Additional planes, overlapping measurements, and independent validation are stronger evidence than a small training residual alone.", "傅里叶幅度对全局相位、平移和共轭翻转保持不变。已知支撑可以排除其中一些自由度，却不能消除不可观测的全局相位或所有可能歧义。额外平面、重叠测量与独立验证，比单独一个很小的拟合残差提供更强的证据。")),
    ],
)

GUIDES["E06"] = dict(
    question=tr("How can phase wrapping flatten a lens, and when does that equivalence fail?", "相位包裹怎样把透镜压平？这种等价关系什么时候失效？"),
    steps=[
        step(0, "Compare equal green-light foci with unequal colour response", "比较绿光下的同一焦点与白光下的不同表现", "A thick lens and a thin relief can focus the design wavelength similarly. Their different white-light behaviour shows that matching one phase profile is only part of the problem.", "厚透镜与薄浮雕在设计波长下可以形成相似焦点。白光下表现不同，说明匹配一个相位分布只是问题的一部分。"),
        step(23, "Translate height into a local phase delay", "把高度换算为局部相位延迟", "Relative to air, glass adds optical path (n − 1)h. The thin element approximation treats each transverse point as an independent phase multiplier.", "相对空气，玻璃增加光程 (n − 1)h。薄元件近似把每个横向位置视为独立的相位乘子。", "thin"),
        step(73, "Remove full 2π turns", "去掉完整的 2π 相位圈", "At one wavelength, removing integer multiples of λ/(n − 1) preserves exp(iφ). The remaining height profile is a kinoform with progressively finer outer zones.", "在单一波长下，去掉 λ/(n − 1) 的整数倍高度，不改变 exp(iφ)。保留下来的高度轮廓就是外侧分区越来越细的相位型衍射透镜。", "wrap"),
        step(126, "Quantize the profile and follow the leaked power", "量化轮廓，并追踪泄漏的功率", "A staircase approximates a continuous phase ramp. Phase errors reduce the intended order’s coherent amplitude and redirect power into other orders.", "台阶轮廓近似连续相位斜坡。相位误差降低目标级次的相干振幅，并把功率分配到其他级次。", "efficiency"),
        step(174, "Change wavelength and lose the phase equivalence", "改变波长，相位等价随之失效", "Fixed zone positions steer longer wavelengths more strongly. The design diffraction order has f ≈ f₀λ₀/λ, while material dispersion also changes its efficiency.", "固定分区会把较长波长偏转得更强。设计衍射级次近似满足 f ≈ f₀λ₀/λ，材料色散还会改变该级次的效率。", "wrap"),
        step(216, "Test the independent-column assumption", "检验各列独立的假设", "Fine zones allow diffraction, reflections, and electromagnetic coupling inside the structure. A full-wave solution can therefore disagree with the local phase-screen prediction.", "细分区会在结构内部产生衍射、反射和电磁耦合，因此全波解可能与局部相位屏预测明显不同。", "thin"),
        step(266, "Simulate the profile that can actually be made", "仿真实际能够制造的轮廓", "Apply the fabricated height profile, then propagate. Sampling, height quantization, and edge rounding all matter before comparing the predicted focused power.", "先施加可制造的高度轮廓，再传播光场。比较预测聚焦功率之前，要计入采样、高度量化和边缘圆化。"),
        step(292, "Use periodic structure to improve the model", "用周期结构完善模型", "The outer zones resemble gratings. E07 uses periodicity to compute their allowed orders and electromagnetic response rather than assigning phase from height alone.", "外侧分区类似光栅。E07 将利用周期性计算允许级次及电磁响应，而不再只由高度直接指定相位。"),
    ],
    bridges=[
        bridge("wrap", 73, "Why is removing material harmless at one colour but not at all colours?", "为什么去掉材料对一种颜色无害，对所有颜色却不成立？",
            eq("h₂π = λ₀/[n(λ₀) − 1]\nΔφ(λ) = 2π [λ₀/λ] [n(λ) − 1]/[n(λ₀) − 1]"),
            p("At λ₀, removing h₂π changes phase by exactly 2π, so the complex transmission is unchanged in the thin-element model. At another wavelength the removed optical path is generally not an integer number of wavelengths. Phase equality at a single frequency therefore does not imply equal group delay or broadband wavefronts.", "在 λ₀ 处，去掉 h₂π 恰好改变 2π 相位，因此薄元件模型中的复透射不变。换一个波长，去掉的光程一般就不再是整数个波长。单一频率的相位相等，并不意味着群延迟或宽带波前也相等。"),
            p("The fixed zone geometry gives the design diffraction order a focal length approximately inversely proportional to wavelength. The amount of power reaching that order also varies with the relief’s wavelength-dependent phase depth. The film’s percentages and chromatic examples describe its chosen elements, not all flat optics or all glass lenses.", "固定分区几何使设计衍射级次的焦距近似与波长成反比；进入该级次的功率还随浮雕相位深度的波长依赖而变化。视频中的百分比和色差例子针对所选元件，不代表所有平面光学元件或所有玻璃透镜。")),
        bridge("efficiency", 143, "Why is efficiency sinc²(1/N), rather than just proportional to the number of levels?", "为什么效率是 sinc²(1/N)，而不是与台阶数成正比？",
            eq("sinc(u) = sin(πu)/(πu)\na₁ = N ∫[−1/(2N), 1/(2N)] e^(i2πu) du = sinc(1/N)\nη₁ = |a₁|²"),
            p("Measure each staircase segment’s phase error relative to the ideal ramp. Over one equal-width segment, that error sweeps a short arc; integrating the unit phasors gives a shorter resultant. All N segments contribute the same aligned resultant to the intended order, giving the sinc amplitude above. Power is amplitude squared.", "把每个台阶的相位与理想斜坡相比。一个等宽台阶内，相位误差扫过一小段圆弧；单位相量积分后的合成矢量会变短。N 个台阶对目标级次贡献相同且同向的合成矢量，因此得到上面的 sinc 振幅；功率则是振幅的模平方。"),
            p("The result assumes a lossless, scalar, uniformly illuminated, ideal N-level approximation to a full 2π ramp. It is the efficiency into the intended diffraction order, not total transmitted power. Reflection, absorption, finite apertures, fabrication error, and vector coupling can reduce an actual device’s performance further.", "该结果假设无损、标量、均匀照明，以及对完整 2π 斜坡的理想 N 级量化。它是目标衍射级次的效率，并非总透射功率。反射、吸收、有限孔径、制造误差和矢量耦合还会进一步降低实际器件表现。")),
        bridge("thin", 216, "What does “thin” mean if the relief is only a micron high?", "浮雕只有一微米高，为什么还可能不够“薄”？",
            p("The approximation Uout(x) = t(x)Uin(x) assumes a local response: light at x is affected only by the material at x. Physical height alone does not establish this. Lateral transport, internal reflections, high index contrast, wavelength-scale features, and resonances can couple neighbouring positions even in a shallow structure.", "近似 Uout(x) = t(x)Uin(x) 假设局部响应：x 处的光只受 x 处材料影响。物理高度小本身不足以证明这一点。横向传播、内部反射、高折射率反差、波长尺度结构及共振，都可能让很浅的结构中的相邻位置发生耦合。"),
            p("A metasurface library improves the local response by solving Maxwell’s equations for a unit cell, including amplitude and phase. Placing different cells next to each other still makes a local-periodicity approximation. Strong gradients or coupling can require a full-device calculation. Test the approximation against a more complete model for the actual geometry and illumination.", "超表面单元库通过求解单元中的麦克斯韦方程，改善局部振幅和相位响应的描述。但把不同单元相邻排列时，仍采用了局部周期近似。强梯度或强耦合可能需要完整器件计算；应针对实际几何与照明，用更完整模型检验近似。")),
    ],
)

GUIDES["E07"] = dict(
    question=tr("How does translational symmetry select optical directions and frequency bands?", "平移对称性如何选择光的方向与频带？"),
    steps=[
        step(0, "Ask how structure creates colour", "从结构为何产生颜色说起", "Grooves separate colours by direction; layered stacks reflect selected bands. Both effects can be understood by asking which waves the structure’s symmetry can connect.", "沟槽按方向分离颜色，多层膜反射特定频带。两者都可以从结构对称性能连接哪些波来理解。"),
        step(21, "Start with a flat interface and conserved kx", "从平界面守恒的 kx 开始", "Continuous translation symmetry preserves tangential phase matching. Intersections with each medium’s k-circle give refraction; no propagating intersection gives an evanescent transmitted field.", "连续平移对称性保持切向相位匹配。与各介质 k 圆的交点给出折射方向；没有传播性交点时，透射场为倏逝场。"),
        step(80, "Replace continuous symmetry with a spatial period", "把连续对称性换成空间周期", "A periodic modulation supplies reciprocal vectors mK. Candidate outgoing waves now have kx,out = kx,in + mK; the dispersion relation determines which orders propagate.", "周期调制提供倒格矢 mK，候选出射波满足 kx,out = kx,in + mK；色散关系决定哪些级次能够传播。", "orders"),
        step(141, "Apply periodicity along propagation", "把周期性放在传播方向上", "Bloch waves reproduce their shape after one period up to a phase. Folding the dispersion into one reciprocal cell identifies where forward and backward waves can couple.", "布洛赫波平移一个周期后只差一个相位。把色散折叠进一个倒空间单元，可以找出前向波和后向波可能耦合的位置。", "gap"),
        step(177, "Turn a crossing into a stop band", "把色散交叉变成禁带", "Index contrast couples phase-matched counterpropagating waves near Bragg resonance. Their eigenfrequencies split, leaving a range without a propagating bulk Bloch mode.", "布拉格共振附近，折射率反差耦合相位匹配的反向传播波，使本征频率分裂，留下没有传播体布洛赫模式的频率区间。", "gap"),
        step(208, "Use RCWA to compute amplitudes, not only allowed directions", "用 RCWA 计算振幅，而不只判断允许方向", "Fourier orders couple through the permittivity profile. Solve the layer modes, match interfaces, and combine scattering matrices to obtain reflected and transmitted powers.", "介电常数分布使傅里叶级次相互耦合。求解层内模式、匹配界面，再组合散射矩阵，才能得到反射和透射功率。", "library"),
        step(256, "Converge the solver, then build a phase library", "先检验求解收敛，再构建相位库", "Increase retained harmonics and check the response. A converged unit-cell sweep can map geometry to complex transmission, but a varying metasurface only borrows periodicity locally.", "增加保留的谐波数并检查响应。收敛的单元扫描能建立几何到复透射的映射，但渐变超表面只在局部借用周期性。", "library"),
        step(289, "Use reflection to guide or store light", "用反射来导引或储存光", "Total internal reflection and Bragg reflection provide two confinement mechanisms. E08 adds the self-consistency condition that selects guided and resonant modes.", "全反射与布拉格反射提供两种限制光的机制。E08 将进一步加入自洽条件，以选择导模和共振模式。"),
    ],
    bridges=[
        bridge("orders", 97, "Why does a grating add momentum, and when is only order zero left?", "为什么光栅会“增加动量”？什么时候只剩零级？",
            eq("t(x) = Σ tm e^(imKx),   K = 2π/Λ\nt(x)e^(ikx,in x) = Σ tm e^[i(kx,in + mK)x]\npropagating order: |kx,in + mK| ≤ nout k₀"),
            p("Multiplication by a periodic transmission shifts the input transverse frequency by each Fourier harmonic. The same momentum selection follows from periodic Maxwell boundary conditions even when a thin transmission mask is inadequate. Selection tells us where orders are allowed; their powers still require solving the electromagnetic response.", "乘以周期透射函数，会让输入横向频率分别平移各个傅里叶谐波。即使薄透射掩模不够准确，周期麦克斯韦边界条件仍给出相同的动量选择。选择规则只告诉我们哪些方向被允许，功率还需要求解电磁响应。"),
            p("At normal incidence into an output medium of index nout, Λ < λ₀/nout excludes nonzero propagating orders on that side. Oblique incidence and a high-index substrate change this condition. Having only the zeroth propagating order does not by itself imply a uniform effective film: evanescent harmonics and resonances may still strongly control its transmission.", "正入射时，若输出介质折射率为 nout，Λ < λ₀/nout 可排除该侧非零传播级次。斜入射和高折射率衬底会改变条件。只剩零级传播并不自动等于均匀有效薄膜：倏逝谐波与共振仍可能强烈控制透射。")),
        bridge("gap", 177, "Does folding a dispersion curve create a band gap?", "把色散曲线折叠起来，就会产生带隙吗？",
            eq("E(z + Λ) = e^(iκΛ)E(z)\nBragg coupling: 2β ≈ mK"),
            p("Folding only relabels equivalent wavevectors. With no periodic index contrast, the folded branches cross freely and no gap opens. A material modulation supplies the coupling between phase-matched forward and backward waves. The coupled standing-wave solutions have different field distributions in the high- and low-index regions, so their frequencies split.", "折叠只是给等价波矢重新标记。若没有周期折射率反差，折叠后的分支自由交叉，不会开隙。材料调制提供相位匹配的前后向波之间的耦合；耦合驻波在高、低折射率区域的场分布不同，因此频率发生分裂。"),
            p("Inside a stop band, the Bloch wavevector is complex and transmission decays with stack thickness. An infinite lossless stack has no propagating bulk solution in that band; a finite stack still tunnels some power and reflects less than one. Gap location and reflectivity also depend on incidence, polarization, layer thicknesses, and losses.", "阻带内的布洛赫波矢为复数，透射随堆栈厚度衰减。无限无损堆栈在该频带没有传播体解；有限堆栈仍会隧穿一部分功率，反射率小于一。带隙位置和反射率还依赖入射角、偏振、层厚与损耗。")),
        bridge("library", 232, "Why can a perfect unit-cell library still predict a lens poorly?", "为什么单元库算得很准，整片透镜仍可能预测不准？",
            p("RCWA solves a structure repeated periodically, retaining a finite set of Fourier harmonics. Converging that harmonic set makes the periodic problem accurate. It does not test the separate assumption that each cell in a varying lens behaves like an infinite array of identical neighbours.", "RCWA 求解周期重复结构，并保留有限个傅里叶谐波。谐波数收敛能提高周期问题的准确度，但并没有检验另一个假设：渐变透镜中的每个单元，是否都像处在无限相同邻居中那样响应。"),
            p("Rapid geometry changes, strong near-field coupling, and resonant cells can violate that local approximation. Store both amplitude and phase, match the operating wavelength and polarization, and validate representative transitions or the assembled device with a larger-domain solver. Check harmonic convergence independently of this model comparison.", "几何快速变化、强近场耦合和共振单元都可能破坏局部近似。单元库应同时保存振幅与相位，并匹配工作波长和偏振；还应使用更大计算域验证代表性的过渡区域或完整器件。谐波收敛与模型比较应分别检查。")),
    ],
)

GUIDES["E08"] = dict(
    question=tr("Which field shapes can remain guided, exchange power, or build up in a resonator?", "哪些光场形状能保持导引、交换功率，或在谐振器中积累？"),
    steps=[
        step(0, "Separate guiding from wavelength selection", "区分导引与选频", "A waveguide confines light transversely; a ring adds a round-trip condition that selects resonant wavelengths. The film builds these two ideas in sequence.", "波导在横向限制光；环形结构再加入往返条件，选择共振波长。视频将依次建立这两个概念。"),
        step(24, "Require a self-consistent transverse field", "要求横向场自洽", "Total internal reflection permits confinement, but only transverse waves that reproduce their phase after a round trip form guided modes.", "全反射允许光被限制在芯层，但只有横向往返后相位自洽的波才能形成导模。", "mode"),
        step(72, "Express the mode condition as an eigenproblem", "把模式条件写成本征值问题", "Assume E(x,z) = ψ(x)e^(iβz), substitute into the wave equation, and solve for allowed β and transverse shapes. A general input propagates as a sum of these modes.", "假设 E(x,z) = ψ(x)e^(iβz)，代入波动方程，求出允许的 β 与横向形状。一般输入通过这些模式的叠加来传播。", "mode"),
        step(124, "Couple two guides and let their supermodes beat", "耦合两根波导，让超模发生拍频", "The combined structure has symmetric and antisymmetric modes with different β. Launching one guide excites both; their relative phase moves the intensity between guides.", "组合结构具有传播常数不同的对称和反对称模式。只激励一根波导会同时激发两者，相对相位的变化使强度在波导间转移。", "beating"),
        step(172, "Close a loop and sum repeated round trips", "闭合成环，并叠加多次往返", "Each round trip contributes a weaker, phase-shifted copy. On resonance the copies align and produce a large circulating field.", "每次往返都贡献一份更弱、相位推进后的副本。共振时这些副本同相，形成较强的环内场。", "quality"),
        step(205, "Connect loss to linewidth and lifetime", "连接损耗、线宽与寿命", "Longer energy storage produces a narrower resonance. The loaded Q includes both internal loss and leakage through coupling ports.", "能量储存越久，共振越窄。加载 Q 同时包含内部损耗与经耦合端口泄漏的影响。", "quality"),
        step(221, "Explain the dark through port by interference", "用干涉解释直通端口变暗", "Light bypassing the ring interferes with light leaking back from it. At critical coupling their through-port amplitudes cancel; the energy goes into the other loss or output channels.", "绕过环的光与从环泄漏回来的光发生干涉。临界耦合时，两者在直通端口的振幅抵消；能量进入其他损耗或输出通道。", "critical"),
        step(242, "Choose an approximation that includes the needed physics", "选择能包含所需物理的近似", "Mode solvers, BPM, and round-trip formulas each answer a different part of the problem. Tight bends, strong back-reflection, and fine structures motivate E09’s full-wave simulation.", "模式求解器、BPM 与往返公式分别回答不同部分的问题。急弯、强后向反射和精细结构将引出 E09 的全波仿真。"),
    ],
    bridges=[
        bridge("mode", 49, "Why are there only certain modes if many rays satisfy total internal reflection?", "许多光线都能全反射，为什么只有某些模式？",
            eq("2kx d + φr,1 + φr,2 = 2πm\n[d²/dx² + k₀²n²(x)] ψ = β²ψ"),
            p("Confinement alone is insufficient: the field must also reproduce itself after transverse propagation and reflection. Reflection phases at both interfaces belong in the round-trip condition. The differential eigenproblem imposes the same self-consistency through boundary matching and decaying cladding fields.", "仅有横向限制还不够：场在横向传播并反射后，必须与自身一致。两个界面的反射相位都要计入往返条件。微分本征值问题通过边界匹配与包层中的衰减场，施加相同的自洽要求。"),
            p("For a bound mode of a simple lossless step-index slab, nclad k₀ < β < ncore k₀. In the scalar matrix written above, the eigenvalue is β²; take the appropriate positive square root for forward propagation. Not every numerical eigenvector is a guided mode: finite windows also discretize radiation states.", "对简单无损阶跃折射率平板的束缚模，nclad k₀ < β < ncore k₀。上面标量矩阵的本征值是 β²，向前传播应取相应正平方根。并非每个数值本征向量都是导模：有限窗口还会把辐射态离散化。")),
        bridge("beating", 135, "Is light gradually leaking between guides, or is it mode interference?", "光是在两根波导之间逐渐泄漏，还是模式在干涉？",
            eq("β± = β₀ ± κ\na₁(z) = e^(iβ₀z) cos(κz),   a₂(z) = i e^(iβ₀z) sin(κz)\nP₂/Ptotal = sin²(κz),   Ltransfer = π/(2κ)"),
            p("In an ideal identical, lossless pair, exciting one guide is an equal superposition of the symmetric and antisymmetric supermodes. Their propagation-constant difference is 2κ. After π/(2κ), their relative phase has changed by π: interference cancels in the launch guide and reinforces in the other.", "在理想的相同无损波导对中，只激励一根波导等于对称与反对称超模的等权叠加。两者传播常数差为 2κ。传播 π/(2κ) 后，相对相位改变 π，于是在输入波导中相消、另一根波导中相长。"),
            p("The evanescent overlap sets κ, while interference describes the resulting power exchange. A 50:50 split occurs at π/(4κ). Unequal guide propagation constants reduce the maximum transfer; the ideal complete-transfer formula should not be applied to a detuned pair without modification.", "倏逝场重叠决定 κ，干涉则描述由此产生的功率交换。在 π/(4κ) 处得到 50:50 分光。两根波导传播常数不等时，最大转移率会下降，不能直接套用理想完全转移公式。")),
        bridge("quality", 205, "Why does a long storage time mean a narrow resonance?", "为什么储存时间越长，共振越窄？",
            eq("energy: W(t) ∝ e^(−t/τE)\nfield: a(t) ∝ e^(−t/(2τE)) e^(−iω₀t)\nΔωFWHM = 1/τE,   Q = ω₀τE = ω₀/ΔωFWHM"),
            p("A slowly decaying field retains a definite oscillation for longer, so its Fourier response is concentrated in a narrower frequency range. Fourier-transforming the exponential amplitude decay gives a Lorentzian power resonance. The factor of two between amplitude and energy decay is essential.", "衰减较慢的场在更长时间内保持确定振荡，因此傅里叶响应集中在更窄频率范围。对指数衰减振幅作傅里叶变换，可得到洛伦兹功率共振。振幅寿命与能量寿命之间的二倍关系不能省略。"),
            p("For an isolated narrow resonance, Q ≈ λ₀/Δλ. Its loaded lifetime counts all energy escape channels, including useful extraction into a waveguide. Thus increasing coupling can broaden a resonance even when the material absorption has not changed. Free spectral range, the spacing between resonances, is a different quantity from linewidth.", "对孤立窄共振，Q ≈ λ₀/Δλ。加载寿命计入所有能量逃逸通道，包括向波导的有用输出。因此即使材料吸收不变，增强耦合也会使共振变宽。相邻共振之间的自由光谱范围是另一个量，不应与线宽混淆。")),
        bridge("critical", 221, "If the through port goes dark, where does the energy go?", "直通端口变暗时，能量去了哪里？",
            eq("single-bus, on resonance: t = (γi − γe)/(γi + γe)\ncritical coupling: γe = γi"),
            p("Here γi and γe are internal and external amplitude-decay rates in a consistent coupled-mode convention. At critical coupling, the direct and ring-leaked fields cancel at the through port. In a single-bus lossy ring, the missing steady-state power is dissipated internally. During turn-on, some power first builds stored energy.", "这里 γi 与 γe 是采用同一耦合模约定的内部和外部振幅衰减率。临界耦合时，直达场与环泄漏场在直通端口抵消。单总线有损环中，稳态下缺失的功率耗散于内部；启动过程中则有一部分功率先用于积累储能。"),
            p("The opening add-drop ring has a second bus. That bus supplies another escape channel, so cancellation at the input bus requires its coupling rate to match the sum of intrinsic loss and coupling to the drop bus. Power can then emerge from the drop port. A lossless single-bus ring is instead an all-pass device in steady state; it does not absorb all input power on resonance.", "开场的加下载环具有第二根总线，它提供额外逃逸通道。输入总线的耦合率应匹配本征损耗与下载总线耦合率之和，才能使输入侧直通场抵消；功率可以从下载端口输出。无损单总线环在稳态下则是全通器件，不会在共振时吸收全部输入功率。")),
    ],
)

GUIDES["E09"] = dict(
    question=tr("How do local field updates produce a wave simulation, and how do we know it is accurate?", "局部场更新怎样组成波动仿真？如何判断结果是否准确？"),
    steps=[
        step(0, "Start with physics the earlier shortcuts miss", "从前面近似遗漏的物理出发", "A pulse couples into a ring and repeatedly leaks out. Resolving propagation, reflection, and fine geometry together motivates solving Maxwell’s equations on a grid.", "脉冲耦合进环，并在多次往返中泄漏。要同时描述传播、反射和精细几何，需要在网格上求解麦克斯韦方程。"),
        step(30, "Connect electric and magnetic changes locally", "在局部连接电场与磁场的变化", "The curl of E drives H, and the curl of H drives E. A localized field disturbance spreads because neighbouring field differences update one another.", "E 的旋度驱动 H，H 的旋度驱动 E。局域场扰动通过相邻场差分相互更新而传播。"),
        step(69, "Place fields where centred differences belong", "把场放在中心差分对应的位置", "Spatial derivatives naturally live between samples. Yee’s grid staggers E and H in space, and leapfrogging staggers them in time, giving an explicit local update.", "空间导数自然位于采样点之间。Yee 网格将 E 与 H 在空间交错，蛙跳更新再将它们在时间交错，形成显式局部更新。", "stagger"),
        step(116, "Separate stability from numerical dispersion", "区分稳定性与数值色散", "A sufficiently small time step prevents unstable growth. A sufficiently fine spatial grid is a separate requirement for phase speed and geometry to converge.", "足够小的时间步避免不稳定增长；足够细的空间网格则是相速度与几何收敛的另一项要求。", "stability"),
        step(161, "Notice that a truncated domain reflects", "注意截断计算域会产生反射", "Stopping the mesh creates an artificial boundary. Ordinary absorption can itself reflect, so an open-domain simulation needs a boundary matched to the outgoing waves.", "直接结束网格会制造人工边界。普通吸收材料本身也可能反射，因此开放域仿真需要与出射波匹配的边界。", "pml"),
        step(184, "Stretch coordinates into a decaying region", "把坐标延伸到衰减区域", "PML transforms outgoing oscillations into decaying waves while preserving the ideal interface match. Discretization and finite thickness still require convergence checks.", "PML 将出射振荡变成衰减波，同时保持理想界面的匹配。离散化与有限厚度仍需通过收敛检查验证。", "pml"),
        step(239, "Excite a band and extract a spectrum", "激励一个频带，再提取光谱", "A broadband pulse contains many frequencies. Fourier analysis of recorded fields, with source normalization and suitable flux monitors, estimates the device’s response across that band.", "宽带脉冲包含多个频率。对记录的场作傅里叶分析，结合源归一化与合适的通量监视器，可以估计器件在该频带内的响应。", "spectrum"),
        step(287, "Treat full wave as a converging numerical model", "把全波计算视为需要收敛的数值模型", "Cell size, geometry representation, simulation duration, and PML all affect accuracy. Once the forward model is trustworthy, E10 differentiates it to improve a design.", "网格尺寸、几何表示、仿真时长与 PML 都影响精度。前向模型可信之后，E10 将对它求导，以改进设计。"),
    ],
    bridges=[
        bridge("stagger", 75, "Why move H half a cell and half a time step away from E?", "为什么要把 H 相对 E 错开半个网格、半个时间步？",
            eq("∂E/∂x |x+Δx/2 ≈ [E(x+Δx) − E(x)]/Δx"),
            p("The difference of two neighbouring E samples estimates a derivative at their midpoint. Storing the relevant H component there aligns the Maxwell update with that centred derivative. In time, E at step n updates H from n − 1/2 to n + 1/2; that new H then updates E from n to n + 1. Neither update needs a simultaneous global solve in the basic explicit scheme.", "相邻两个 E 样本的差，估计的是中点处的导数。把对应 H 分量放在那里，就让麦克斯韦更新与中心差分对齐。时间上，n 时刻的 E 将 H 从 n − 1/2 更新到 n + 1/2；新的 H 再将 E 从 n 更新到 n + 1。基本显式格式的两步都不需要同时求解全局方程组。"),
            p("This structure gives second-order differences for smooth fields on the standard grid. Interfaces, curved boundaries, dispersive materials, and source placement need additional care. A single scalar ε per cell describes the simple nondispersive material model in the film, not every electromagnetic material.", "标准网格上，这种结构对光滑场给出二阶差分精度。界面、曲面边界、色散材料和源位置需要额外处理。视频中每个网格一个标量 ε 的描述适用于简单无色散材料模型，并不涵盖所有电磁材料。")),
        bridge("stability", 116, "Why can a simulation be stable and still give the wrong wave speed?", "为什么仿真不发散，波速却仍然可能错误？",
            eq("Δt ≤ 1 / [vmax √(Δx⁻² + Δy⁻² + Δz⁻²)]\n2D square grid in vacuum: cΔt/Δx ≤ 1/√2"),
            p("For the standard explicit Yee scheme in a simple lossless medium, the Courant bound keeps the discrete update’s wave modes from growing spuriously. Use only the active dimensions in the formula. The film’s circle-inside-a-diamond picture gives intuition; the numerical stability condition is a property of the update equations.", "对简单无损介质中的标准显式 Yee 格式，Courant 上限防止离散更新的波动模式出现非物理增长。公式只计入实际求解的维度。视频中圆位于菱形内部的图像提供直觉，数值稳定条件本身来自更新方程。"),
            p("Below that bound, finite differences still have a dispersion relation different from Maxwell’s continuous one. Phase speed depends on wavelength and direction. Resolve the shortest relevant wavelength inside the highest-index material, then refine further until the observable converges. Ten to twenty cells per wavelength is a starting estimate, not an accuracy certificate; resonances and small gaps often demand more.", "即使低于该上限，有限差分的色散关系仍与连续麦克斯韦方程不同，相速度会依赖波长和方向。应解析最高折射率材料内最短的相关波长，再继续加密，直到观测量收敛。每波长十到二十个网格只是起始估计，不是精度保证；共振与小间隙往往需要更多网格。")),
        bridge("pml", 192, "How can an absorbing region avoid reflecting at its entrance?", "吸收区域如何避免在入口处反射？",
            eq("x̃ = x + (i/ω)∫ σ(s) ds\ne^(ikx̃) = e^(ikx) exp[−(k/ω)∫ σ(s) ds]"),
            p("With the chosen time convention, a positive imaginary coordinate stretch makes an outgoing plane wave decay. The transformed Maxwell equations include matched electric and magnetic responses, so their ideal continuum interface retains the original wave impedance. Simply adding electric loss to an ordinary material does not make that same match.", "在所选时间约定下，正的虚坐标拉伸使出射平面波衰减。变换后的麦克斯韦方程包含匹配的电、磁响应，因此理想连续界面保留原有波阻抗。只给普通材料增加电损耗，并不能得到同样的匹配。"),
            p("The equation above explains the mechanism for the simple outgoing-wave case. A finite discretized PML is not reflection-free for every problem. Use a gradual profile, enough thickness, and space between the structure and absorber; repeat with changed PML settings. Grazing incidence, evanescent fields, and some inhomogeneous or backward-wave media need particular care.", "上式解释的是简单出射波情形的机制。有限离散 PML 并不会对所有问题完全无反射。应使用渐变剖面、足够厚度，并在结构与吸收层之间留出空间，再改变 PML 参数复查。掠入射、倏逝场以及某些非均匀或后向波介质尤其需要谨慎处理。")),
        bridge("spectrum", 249, "How can one short pulse give many wavelengths, and what limits the result?", "一个短脉冲怎样给出多个波长的响应？限制又是什么？",
            eq("linear response: Eout(ω) = H(ω) Ein(ω)\nfrequency resolution scale: Δf ~ 1/Trecord"),
            p("In a linear time-invariant system, different frequencies respond independently. A pulse probes the frequencies where its source spectrum has useful power. Transform the measured fields in time and normalize to the incident spectrum; transmission and reflection require power flux or mode amplitudes, not an arbitrary single field sample.", "在线性时不变系统中，不同频率独立响应。脉冲探测的是源谱中具有足够功率的频率。应对测得的场作时间傅里叶变换，并按入射谱归一化；透射和反射需要功率通量或模式振幅，而不是任意单点场值。"),
            p("Finite recording time broadens spectral features and can truncate a resonator’s long tail. A very narrow resonance needs a long run even if the excitation is brief. Check source bandwidth, monitor definitions, residual stored energy, and record-length convergence before trusting a spectrum.", "有限记录时间会展宽谱特征，还可能截断谐振器的长尾。即使激励很短，极窄共振仍需要长时间运行。可信光谱需要检查源带宽、监视器定义、剩余储能与记录时长收敛。")),
    ],
    sources=[dict(title=tr("Meep · PML assumptions and convergence", "Meep · PML 的假设与收敛"), url="https://meep.readthedocs.io/en/latest/Perfectly_Matched_Layer/")],
)

GUIDES["E10"] = dict(
    question=tr("How can one extra solve give a design gradient for thousands of parameters?", "为什么只多求解一次，就能得到成千上万个设计参数的梯度？"),
    steps=[
        step(0, "Replace a hand-drawn shape with an objective", "用目标函数替代手绘形状", "A compact splitter is scored by useful output power. The reported efficiencies belong to the film’s particular simulated examples; the general question is how to improve the score systematically.", "用有效输出功率评价紧凑分束器。视频中的效率对应其特定仿真实例；一般性问题是怎样系统地提升评分。"),
        step(28, "Parameterize the device and expose the finite-difference cost", "参数化器件，并看到有限差分的代价", "Changing one pixel and rerunning estimates one derivative. Repeating for every parameter makes each optimization step expensive, so the bottleneck is the whole gradient.", "改变一个像素并重跑仿真，只能估计一个导数。对每个参数重复此操作，使每一步优化都很昂贵；瓶颈是整个梯度的计算。", "two-solves"),
        step(68, "Differentiate the field equation", "对场方程求导", "Write the fixed-frequency simulation as A(p)x = b. Differentiation relates a material change to the resulting field change, but naïvely solving that relation still costs one solve per parameter.", "把固定频率仿真写成 A(p)x = b。求导把材料变化与场变化联系起来，但直接逐项求解仍需每个参数一次计算。", "two-solves"),
        step(88, "Reorder the derivative contraction", "改变导数收缩的运算顺序", "Solve once for the objective’s adjoint field, then contract it with each local material perturbation and the forward field. The expensive solve count no longer scales with parameter count.", "先求解一次目标函数对应的伴随场，再将它与各局部材料扰动及前向场做收缩。昂贵求解的次数不再随参数数目增长。", "two-solves"),
        step(117, "Interpret the adjoint as sensitivity from the outputs", "把伴随解释为从输出传回的敏感度", "A parameter perturbation scatters the forward field locally. The adjoint weights how that scattered field changes the selected objective at the outputs, including its phase.", "参数扰动会在局部散射前向场。伴随场按相位等信息加权，判断这一散射如何改变输出处所选目标函数。", "backward"),
        step(164, "Recognize reverse-mode differentiation in a propagation chain", "在传播链中认出反向模式求导", "Backpropagation applies the adjoint of each operation in reverse order. For a phase mask and unitary propagating-wave model, this looks like propagating a sensitivity field backward.", "反向传播按相反顺序施加各操作的伴随。对相位掩模与幺正传播波模型，它看起来就像把敏感度场向后传播。", "inverse"),
        step(213, "Optimize the complete imaging task", "优化完整成像任务", "An optical design can be scored after noisy measurement and reconstruction. A depth-stable, recoverable PSF may be preferable to a perfect focus at just one depth.", "光学设计可以在含噪测量与重建之后评分。跨深度稳定且可恢复的 PSF，可能比只在一个深度完美聚焦更有价值。", "validation"),
        step(250, "Add fabrication constraints and independent validation", "加入制造约束与独立验证", "A gradient improves the stated model and objective locally. Binarization, feature size, diverse operating conditions, and a more accurate validation model determine whether the design remains useful outside that optimization.", "梯度在局部改善指定模型与目标。二值化、最小特征尺寸、多样工作条件以及更准确的验证模型，决定设计在优化之外是否仍然有效。", "validation"),
    ],
    bridges=[
        bridge("two-solves", 83, "Where do the thousands of solves disappear?", "成千上万次求解究竟在哪里被省掉了？",
            eq("A x = b  ⇒  A (∂x/∂pj) = ∂b/∂pj − (∂A/∂pj)x\nreal-variable form: Aᵀλ = ∂F/∂x\ndF/dpj = ∂F/∂pj + λᵀ[∂b/∂pj − (∂A/∂pj)x]"),
            p("A direct sensitivity method solves for ∂x/∂pj separately for every parameter. The adjoint instead solves for one λ that represents how the scalar objective responds to the entire field. Once x and λ are known, each parameter derivative needs only the corresponding contraction. Local material parameters make those contractions especially cheap.", "直接敏感度方法为每个参数分别求解 ∂x/∂pj。伴随法则只求一个 λ，用来表示标量目标对整个场的敏感度。知道 x 与 λ 后，每个参数导数只需计算对应收缩；局部材料参数会让这种收缩尤其便宜。"),
            p("Two solves means one forward plus one adjoint for one scalar objective and one source/frequency state of a linear field problem. Multiple independent states generally need additional forward/adjoint work, and every optimization iteration repeats it. The cheap contractions and parameter filtering still scale with design size.", "“两次求解”指线性场问题中，一个标量目标、一个源与频率状态所需的一次前向加一次伴随。多个独立状态通常需要更多前向与伴随计算，每次优化迭代也要重复。较便宜的收缩和参数滤波仍随设计规模增长。")),
        bridge("backward", 117, "Does “send light backward” literally mean reversing the simulation?", "“把光倒着发回去”就是字面上的逆转仿真吗？",
            eq("complex convention: δF = 2 Re(q†δx) + explicit parameter terms\nA†λ = q\ndF/dpj = explicit term + 2 Re{λ†[∂b/∂pj − (∂A/∂pj)x]}"),
            p("For complex fields and a real objective, the derivative convention must be stated. The Hermitian-adjoint form above uses A†. An equivalent derivation can use a transpose solve after conjugating the adjoint variable and source appropriately. The film’s Aᵀ picture assumes a reciprocal, suitably represented operator; symmetry is not a statement that A is real or Hermitian.", "复光场与实目标函数需要明确求导约定。上面的厄米伴随形式使用 A†；对伴随变量与源作适当共轭后，也可以得到等价的转置求解形式。视频中 Aᵀ 的图像假设算子互易且表示方式适当；对称并不意味着 A 为实数或厄米矩阵。"),
            p("The adjoint source is weighted by the objective derivative, not simply an identical source placed at every output. Loss, nonreciprocity, absorbing boundaries, and discretization make a literal time-reversal story insufficient. What must hold is the discrete adjoint equation for the exact forward computation being differentiated.", "伴随源应按目标导数加权，不能简单地在每个输出放一个相同光源。损耗、非互易性、吸收边界和离散化都会让字面上的时间反演叙述不够完整。真正必须满足的是：伴随方程与被求导的具体离散前向计算一致。")),
        bridge("inverse", 179, "When is the adjoint propagator different from backward propagation?", "什么时候伴随传播不等于反向传播？",
            eq("propagating: H(z) = e^(ikz z),   H* = H(−z) = H⁻¹\nevanescent: H(z) = e^(−αz),   H* = e^(−αz) ≠ H⁻¹ = e^(+αz)"),
            p("For real kz in a lossless medium, H has unit magnitude, so conjugating it is equivalent to reversing z. For an evanescent component, the adjoint retains the decay; the mathematical inverse would amplify it. Aperture clipping and loss also make the adjoint different from an inverse. A sensitivity backpass does not recover information erased by the forward model.", "无损介质中 kz 为实数时，H 的模为一，共轭等价于反转 z。对倏逝分量，伴随保留衰减，数学逆算子却会放大它。孔径截断与损耗也会使伴随不同于逆算子。敏感度反传不会恢复前向模型抹掉的信息。"),
            p("Likewise, the adjoint of a discrete FFT includes normalization factors unless the transform is defined to be unitary. Automatic differentiation tracks the actual implementation, including those factors. Check a directional derivative against finite differences before trusting a custom backward operator.", "离散 FFT 的伴随同样涉及归一化因子，除非采用幺正变换定义。自动微分跟踪的是实际实现，包括这些系数。使用自定义反向算子之前，应把方向导数与有限差分比较。")),
        bridge("validation", 256, "If the score improves, why might the manufactured design still fail?", "评分提高了，为什么制造出来的设计仍可能失败？",
            p("An optimizer finds opportunities in the model it sees. Intermediate material values, sub-grid features, omitted vector effects, a narrow training wavelength, or an unrealistic reconstruction noise model can all improve the simulated score without improving the real device. A good gradient cannot correct an incomplete objective or forward model.", "优化器会利用它所看到的模型中的机会。中间材料值、网格以下的特征、遗漏的矢量效应、过窄的训练波长或不现实的重建噪声模型，都可能只改善仿真评分而不改善真实器件。正确梯度无法自动修补不完整的目标或前向模型。"),
            p("Parameterize or constrain manufacturable structures, include relevant wavelengths, sources, depths, and noise in the objective, and validate the final geometry with refined settings or an independent solver. Compare against the same baseline and operating conditions. Gradient-based improvement is local; it does not certify a global optimum.", "应参数化或约束可制造结构，在目标中纳入相关波长、光源、深度和噪声，并用加密设置或独立求解器验证最终几何。比较时应使用相同基线与工作条件。基于梯度的改善是局部的，不能证明全局最优。")),
    ],
    sources=[dict(title=tr("Steven G. Johnson · Notes on adjoint methods", "Steven G. Johnson · 伴随方法讲义"), url="https://math.mit.edu/~stevenj/18.336/adjoint.pdf")],
)
