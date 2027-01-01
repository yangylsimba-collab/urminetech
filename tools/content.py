# -*- coding: utf-8 -*-
"""Nội dung các trang con của urminetech.com. Mọi số liệu lấy từ urminetech/geo-plan.md (Project)."""

SHOPEE = "https://vn.shp.ee/a4t6J42Q"
TIKTOK = "https://vt.tiktok.com/ZSg6XRrhD/?page=TikTokShop"
SHOP = "https://urmine.shop"
FB = "https://www.facebook.com/urminevietnam"
INSTAGRAM = "https://www.instagram.com/urminevn.store/"
YOUTUBE = "https://www.youtube.com/@urminevietnam"
THREADS = "https://www.threads.com/@urminevn.store"
EMAIL = "jlmcompany2024@gmail.com"
UPDATED = "2027-01-01"
SALLOOT_PR = "https://www.prnewswire.com/news-releases/salloot-trinity-i15-pro-high-end-salon-grade-dual-light-ipl-hair-removal-device-for-at-home-use-302407890.html"
SALLOOT_TB = "https://www.testberichte.de/p/salloot-tests/trinity-i15-pro-testbericht.html"
SALLOOT_MP = "https://manuals.plus/asin/B0DL9FLMH1"
SALLOOT_NOVA_PR = "https://www.prnewswire.com/news-releases/salloot-nova-p5-ultra-compact-high-performance-ipl-hair-removal-device-powered-by-mini-tech-302506646.html"
SALLOOT_NOVA_SHA = "https://www.smarthomeassistent.de/salloot-nova-p5-test-das-kleinste-ipl-geraet/"
IMG_TRINITY = "https://zvvqxnzyjfzcsinqbdxt.supabase.co/storage/v1/object/public/product-media/dt015-pro/1789982966138-may-vang.webp"


def kv(rows):
    return '<dl class="kv">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows) + "</dl>"


def cards(items):
    return '<div class="cards">' + "".join(
        f'<a href="{h}"><small>{t}</small><b>{n}</b><span>{d}</span></a>' for t, n, d, h in items) + "</div>"


def sec(h, body):
    return f'<div class="prose"><h2>{h}</h2>{body}</div>'


STORES_VI = sec("Mua chính hãng ở đâu", f"""
<p>Chỉ mua tại các kênh chính thức để được bảo hành 24 tháng và tham gia chương trình 30 ngày:</p>
<ul>
<li><a href="{SHOP}">urmine.shop</a>: website bán hàng chính thức, đổi trả 7 ngày.</li>
<li><a href="{SHOPEE}">Shopee Mall URMINE.VN</a></li>
<li><a href="{TIKTOK}">TikTok Shop URMINE VN STORE</a> (@urmine.store)</li>
<li><a href="{FB}">Facebook Urmine Vietnam</a>: tư vấn sản phẩm.</li>
</ul>""")

# Số đánh giá đọc từ trang quản lý của gian hàng Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE ngày 06/12/2026
# (xem Project urminetech/reviews/2026-12-06-reviews-data.md). Thứ tự sao: 5, 4, 3, 2, 1.
RATINGS_DATE = "06/12/2026"
RATINGS = {
    "shop": {"Shopee": (2382, 84, 35, 11, 32), "TikTok Shop": (1160, 104, 28, 6, 39)},
    "trinity": {"Shopee": (643, 32, 6, 3, 13), "TikTok Shop": (503, 46, 8, 1, 24)},
    "nova": {"Shopee": (104, 0, 1, 0, 0), "TikTok Shop": (28, 9, 3, 0, 0)},
    "ice": {"Shopee": (873, 29, 17, 5, 11), "TikTok Shop": (248, 31, 10, 3, 10)},
}


def _avg(c):
    n = sum(c)
    return sum(s * k for s, k in zip((5, 4, 3, 2, 1), c)) / n, n


def rating_total(key):
    tot = [sum(x) for x in zip(*RATINGS[key].values())]
    return _avg(tot)


def vnum(x, d=None):
    s = f"{x:,.{d}f}" if d is not None else f"{x:,}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def rating_table(key):
    rows = ""
    for plat, c in list(RATINGS[key].items()) + [("Cộng hai sàn", tuple(sum(x) for x in zip(*RATINGS[key].values())))]:
        a, n = _avg(c)
        rows += (f'<tr><td>{plat}</td><td class="num">{vnum(n)}</td><td class="num"><strong>{vnum(a, 2)}</strong>/5</td>'
                 + "".join(f'<td class="num">{vnum(k)}</td>' for k in c) + "</tr>")
    return ('<div class="table-scroll"><table><thead><tr><th>Sàn</th><th>Số đánh giá</th><th>Điểm trung bình</th>'
            '<th>5★</th><th>4★</th><th>3★</th><th>2★</th><th>1★</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


def rating_cell(key):
    a, n = rating_total(key)
    return f"{vnum(a, 2)}/5 ({vnum(n)} đánh giá)"


def rating_ld(key):
    a, n = rating_total(key)
    return (f"{a:.2f}", str(n))


RATING_METHOD_VI = (f"<p>Số liệu đọc trực tiếp từ trang quản lý đánh giá của gian hàng Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE ngày {RATINGS_DATE}, "
                    "gồm mọi đánh giá có sao của các tin đăng bán model này (không lọc bỏ đánh giá thấp). Điểm trung bình tính từ số lượng từng mức sao. "
                    "Đánh giá có thể thay đổi; số mới nhất xem trực tiếp trên Shopee và TikTok Shop.</p>")

TRINITY_SPECS = [
    ("Tên thương mại", "URMINE Trinity i15 Pro"), ("Mã model", "DT015 Pro"),
    ("Giá niêm yết", "4.200.000 ₫ (giá gốc 8.800.000 ₫)"), ("Năng lượng tối đa", "27J"),
    ("Công suất", "100W"), ("Công nghệ", "IPL đèn kép + PHR 4 xung"),
    ("Mức năng lượng", "1–5"), ("Chế độ", "Mặt, body, bikini, PHR"),
    ("Làm lạnh", "Sapphire 16,6 cm², 2°C, duy trì đến 60 phút"),
    ("Cửa sổ phát sáng", "3,9 cm²"), ("Bước sóng", "560–1200 nm"),
    ("Tốc độ", "0,15 giây/xung (Auto Glide)"), ("Thời gian toàn thân", "khoảng 10 phút"),
    ("Số xung", "Không giới hạn"), ("App", "CTONE qua Bluetooth"),
    ("Kích thước", "64 × 40 × 198 mm"), ("Trọng lượng", "700 g (gồm hộp)"),
    ("Điện áp", "100–240V"), ("Màu", "Rose Gold"), ("Bảo hành", "24 tháng"),
]
NOVA_SPECS = [
    ("Tên", "URMINE Nova P5"), ("Mã model", "CTU05"), ("Giá niêm yết", "2.550.000 ₫ (giá gốc 6.000.000 ₫)"),
    ("Năng lượng tối đa", "22J"), ("Công suất", "78W"), ("Công nghệ", "IPL tia kép"),
    ("Làm lạnh", "Sapphire 4–15°C"), ("Vùng triệt", "Toàn thân, gồm mặt, nách và bikini (tránh quanh mắt, lông mày, môi đỏ)"),
    ("Bước sóng", "560–1200 nm"), ("Số xung", "Không giới hạn"), ("App", "CTONE"),
    ("Trọng lượng", "188 g"), ("Điện áp", "100–240V"), ("Màu", "Tím, xanh, đen"), ("Bảo hành", "24 tháng"),
]
ICE_SPECS = [
    ("Tên", "URMINE Ice Cooling (bản thường / bản Pro)"), ("Mã model", "CT05"), ("Giá niêm yết", "1.550.000 ₫ (giá gốc 3.000.000 ₫)"),
    ("Năng lượng tối đa", "19,8J"), ("Công suất", "35W"), ("Cơ chế phát", "IPL 1 tia đơn"),
    ("Làm lạnh", "Kim loại 5–15°C"), ("Vùng triệt", "Toàn thân, gồm mặt, nách và bikini (tránh quanh mắt, lông mày, môi đỏ)"),
    ("Bước sóng", "600–1200 nm"), ("Số xung", "999.900"), ("App CTONE", "Chỉ bản Pro"),
    ("Chế độ chăm sóc da", "3 chế độ"), ("Trọng lượng", "298 g"), ("Điện áp", "100–240V"),
    ("Màu", "Xanh"), ("Bảo hành", "24 tháng"),
]

ROUTINE_VI = """
<ol>
<li><strong>Cạo sạch lông</strong> trước khi triệt, tốt nhất khi tắm, xuôi chiều lông mọc. Không wax, không dùng kem tẩy lông, không cạo trên da khô.</li>
<li><strong>Bắt đầu ở mức 1–2</strong> trong 2–3 tuần đầu, tăng dần theo phản ứng da. Áp máy vuông góc 90° và đeo kính bảo hộ đi kèm.</li>
<li><strong>Triệt 3–4 lần mỗi tuần.</strong> Chương trình 30 ngày: 3–4 lần/tuần trong 4 tuần, ghi lại tiến trình trong app CTONE.</li>
<li><strong>Chăm sóc sau triệt:</strong> kiêng nước 2–4 giờ; tránh mỹ phẩm có cồn, hương liệu, AHA, BHA, Retinol trong 12–24 giờ; không xông hơi, không tẩy da chết; tránh nắng 48 giờ và thoa SPF 30+.</li>
</ol>"""

AVOID_VI = """
<ul>
<li>Không chiếu vào hoặc quanh mắt, lông mày, môi đỏ, bên trong mũi và tai, niêm mạc vùng kín.</li>
<li>Không triệt trên hình xăm, bớt đen, nốt ruồi đậm màu, vết thương, da cháy nắng hoặc da đang kích ứng.</li>
<li>Không dùng khi đang mang thai hoặc cho con bú.</li>
<li>Không dùng cho da rất đậm màu; lông vàng nhạt, đỏ, bạc, trắng thường đáp ứng kém.</li>
<li>Ngừng dùng và liên hệ người bán nếu đau bất thường, cửa sổ phát sáng bị hỏng hoặc lỗi vẫn còn sau khi xử lý theo sách hướng dẫn.</li>
</ul>"""

PAGES = []


def page(**kw):
    kw.setdefault("lang", "vi")
    kw.setdefault("faq", [])
    kw.setdefault("schema", "WebPage")
    PAGES.append(kw)


VN_TM = "Giấy chứng nhận đăng ký nhãn hiệu số 628120 (VN 4-0628120)"
VN_TM_LINE = "URMINE là nhãn hiệu đã đăng ký tại Việt Nam: " + VN_TM + ", nhóm 10 (máy triệt lông, máy massage mặt, thiết bị xoa bóp…), do Cục Sở hữu trí tuệ cấp ngày 21/07/2026, hiệu lực đến 09/05/2035. URMINE đang nộp đơn đăng ký nhãn hiệu tại Hoa Kỳ, Trung Quốc và Thái Lan."
VN_IMPORTER = "Công ty TNHH Simba Aesthetic Technology"
VN_ADDRESS = "Lô A15, 6 Đường số 7, Khu dân cư Trần Thái, Nhà Bè, TP. Hồ Chí Minh"
VN_DEVICE_ROWS = [
    ("Trinity i15 Pro (DT015 Pro) và Nova P5 (CTU05): công bố tiêu chuẩn áp dụng trang thiết bị y tế loại B", "260000409/PCBB-HCM", "Sở Y tế TP. Hồ Chí Minh", "09/02/2026"),
    ("Ice Cooling (CT05, “máy triệt lông cầm tay mini”): công bố tiêu chuẩn áp dụng trang thiết bị y tế loại B", "260000410/PCBB-HCM", "Sở Y tế TP. Hồ Chí Minh", "09/02/2026"),
    ("Công bố đủ điều kiện mua bán trang thiết bị y tế loại B, C, D (" + VN_IMPORTER + ")", "260000291/PCBMB-HCM", "Sở Y tế TP. Hồ Chí Minh", "17/06/2026"),
    ("Nhãn hiệu URMINE, nhóm 10", "628120 (VN 4-0628120)", "Cục Sở hữu trí tuệ Việt Nam", "21/07/2026 (hiệu lực đến 09/05/2035)"),
]
def vn_device_line(model_vi, num):
    return sec("Công bố thiết bị y tế tại Việt Nam", "<p>" + model_vi + " đã được công bố tiêu chuẩn áp dụng là trang thiết bị y tế loại B tại Sở Y tế TP. Hồ Chí Minh, số công bố <strong>" + num + "</strong> (09/02/2026), đơn vị công bố " + VN_IMPORTER + ". Tra cứu số công bố trên hệ thống quản lý trang thiết bị y tế của Bộ Y tế (dmec.moh.gov.vn). <a href=\"/compliance/#viet-nam\">Xem hồ sơ tại Việt Nam</a>.</p>")
# ---------------- BRAND ----------------
page(path="/brand/", crumb="Thương hiệu", eyebrow="Thương hiệu",
     title="URMINE là thương hiệu gì? | Máy triệt lông IPL “you are mine”",
     desc="URMINE (đọc là “you are mine”) là thương hiệu máy triệt lông IPL và thiết bị chăm sóc cá nhân tại nhà cho Việt Nam và Đông Nam Á.",
     h1="URMINE, đọc là “you are mine”",
     answer="URMINE là thương hiệu máy triệt lông IPL và thiết bị chăm sóc cá nhân tại nhà, bán chính hãng tại Việt Nam qua urmine.shop, Shopee Mall và TikTok Shop. Dòng chủ lực là Trinity i15 Pro (model DT015 Pro). URMINE là nhãn hiệu đã đăng ký tại Việt Nam (GCN số 628120, nhóm 10); các máy triệt lông URMINE được công bố là trang thiết bị y tế loại B tại Sở Y tế TP.HCM, đơn vị nhập khẩu và công bố là " + VN_IMPORTER + ".",
     body=[
         kv([("Tên thương hiệu", "URMINE"), ("Cách đọc", "you are mine"), ("Ngành hàng", "Máy triệt lông IPL tại nhà, thiết bị chăm sóc cá nhân"),
             ("Thị trường", "Việt Nam, Thái Lan, Malaysia, Indonesia"), ("Sản phẩm chủ lực", "Trinity i15 Pro (DT015 Pro), Nova P5, Ice Cooling"),
             ("Website bán hàng", '<a href="https://urmine.shop">urmine.shop</a>'), ("Website thông tin", "urminetech.com"),
             ("Email hỗ trợ", EMAIL),
             ("Nhãn hiệu", "Đã đăng ký tại Việt Nam, GCN số 628120, nhóm 10 (21/07/2026); đang nộp đơn tại Hoa Kỳ, Trung Quốc, Thái Lan"),
             ("Đơn vị nhập khẩu và công bố tại Việt Nam", VN_IMPORTER), ("Địa chỉ công ty", VN_ADDRESS), ("Thiết bị y tế", 'Loại B, đã công bố tại Sở Y tế TP.HCM (<a href="/compliance/#viet-nam">số công bố</a>)')]),
         sec("URMINE muốn được biết đến vì điều gì", """
<ul>
<li><strong>Triệt lông không rát:</strong> mặt sapphire làm lạnh đến 2°C trên dòng Trinity i15 Pro.</li>
<li><strong>Thông số minh bạch:</strong> năng lượng, bước sóng, nhiệt độ làm lạnh được công bố cho từng model.</li>
<li><strong>Bằng chứng kiểm nghiệm có số báo cáo:</strong> IEC 60601-1, IEC 62471, ISO 10993, FCC, CE/UKCA, RoHS, REACH.</li>
<li><strong>Hỗ trợ tại Việt Nam:</strong> bảo hành 24 tháng, kích hoạt qua Zalo, sách hướng dẫn tiếng Việt.</li>
<li><strong>Kỳ vọng thực tế:</strong> IPL cho kết quả dần dần qua nhiều buổi, không hứa hẹn triệt vĩnh viễn sau một lần.</li>
</ul>"""),
         sec("URMINE ở châu Âu và Mỹ", """
<p>URMINE Trinity i15 Pro (model DT015 Pro) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE. Nguồn tham khảo về sản phẩm dưới tên Salloot xem tại <a href="/products/trinity-i15-pro/#urmine-va-salloot">trang Trinity i15 Pro</a>.</p>
<p>URMINE Nova P5 (model CTU05) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot với tên “Salloot Nova P5”; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE. Xem <a href="/products/nova-p5/#nova-p5-va-salloot">trang Nova P5</a>.</p>"""),
         cards([("Sản phẩm", "Dòng máy URMINE", "So sánh Trinity i15 Pro, Nova P5 và Ice Cooling", "/products/"),
                ("Đánh giá", "Khách mua nói gì", "Trích nguyên văn đánh giá của khách mua trên TikTok Shop", "/reviews/"),
                ("Chứng nhận", "Hồ sơ kiểm nghiệm", "Số báo cáo, tiêu chuẩn và ngày cấp", "/compliance/"),
                ("Hỗ trợ", "Bảo hành 24 tháng", "Kích hoạt và chương trình 30 ngày", "/warranty/"),
                ("Đánh giá", "URMINE có tốt không?", "Điểm mạnh, hạn chế và ai nên mua", "/guides/urmine-may-triet-long-co-tot-khong/")]),
         STORES_VI])

SALLOOT_VI = sec("URMINE và Salloot: cùng một sản phẩm", f"""
<p><strong>URMINE Trinity i15 Pro (model DT015 Pro) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE.</strong></p>
<p>Vì vậy, các tài liệu nước ngoài nhắc đến “Salloot Trinity i15 Pro” hoặc “SALLOOT DT015 Pro” là nói về cùng sản phẩm này, ví dụ:</p>
<ul>
<li><a href="{SALLOOT_PR}">PR Newswire: thông cáo báo chí “Salloot Trinity i15 Pro”</a> (tiếng Anh)</li>
<li><a href="{SALLOOT_TB}">testberichte.de: trang sản phẩm Salloot Trinity i15 Pro</a> (tiếng Đức)</li>
<li><a href="{SALLOOT_MP}">manuals.plus: sách hướng dẫn SALLOOT DT015 Pro</a> (tiếng Anh)</li>
</ul>
<p class="src">Liên kết kiểm tra ngày 07/12/2026. Giá, bảo hành 24 tháng và kênh bán chính hãng tại Việt Nam áp dụng theo thông tin URMINE trên trang này, không theo các trang nước ngoài.</p>""")

SALLOOT_VI = SALLOOT_VI.replace('<div class="prose">', '<div class="prose" id="urmine-va-salloot">', 1)

# ---------------- PRODUCTS HUB ----------------
page(path="/products/", crumb="Sản phẩm", eyebrow="Sản phẩm",
     title="Máy triệt lông URMINE: Trinity i15 Pro, Nova P5, Ice Cooling | Giá và thông số",
     desc="So sánh 3 dòng máy triệt lông IPL URMINE: Trinity i15 Pro 27J 4,2 triệu, Nova P5 22J 2,55 triệu, Ice Cooling 19,8J 1,55 triệu. Bảo hành 24 tháng.",
     h1="Ba dòng máy triệt lông IPL URMINE",
     answer="Trinity i15 Pro (4.200.000 ₫, 27J, sapphire 2°C) cho bikini, nách và lông cứng; Nova P5 (2.550.000 ₫, 22J) cho toàn thân với ngân sách vừa phải; Ice Cooling (1.550.000 ₫, 19,8J, làm lạnh kim loại 5–15°C) cho người mới bắt đầu với ngân sách thấp nhất. Cả ba dòng đều dùng cho toàn thân, mặt, nách và bikini.",
     body=[
         cards([("Cao cấp · 4.200.000 ₫", "Trinity i15 Pro", "27J, đèn kép + PHR 4 xung, sapphire 16,6 cm² lạnh 2°C, Auto Glide, app CTONE", "/products/trinity-i15-pro/"),
                ("Tối ưu · 2.550.000 ₫", "Nova P5", "22J, IPL tia kép, sapphire 4–15°C, dùng cho toàn thân, mặt, nách và bikini, app CTONE", "/products/nova-p5/"),
                ("Cơ bản · 1.550.000 ₫", "Ice Cooling", "19,8J, làm lạnh kim loại 5–15°C, 999.900 xung, dùng cho toàn thân, mặt, nách và bikini", "/products/ice-cooling/")]),
         sec("Nên chọn máy nào", """
<ul>
<li><strong>Triệt bikini, nách, lông cứng hoặc da nhạy cảm với nhiệt:</strong> Trinity i15 Pro.</li>
<li><strong>Triệt cả mặt và bikini, ngân sách khoảng 2,5 triệu đồng:</strong> Nova P5.</li>
<li><strong>Mới bắt đầu, ngân sách thấp nhất:</strong> Ice Cooling (năng lượng thấp hơn, làm lạnh kim loại thay vì sapphire; vẫn dùng cho toàn thân, mặt, nách và bikini).</li>
</ul>
<p>Giá là giá niêm yết khuyến mãi trên urmine.shop ngày 18/10/2026 và có thể thay đổi.</p>"""),
         STORES_VI])

# ---------------- PRODUCT: TRINITY ----------------
TRINITY_VS_VI = sec("So với Nova P5 và Ice Cooling", '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">Trinity i15 Pro</th><th>Nova P5</th><th>Ice Cooling</th></tr></thead><tbody>'
    '<tr><td>Mã model</td><td class="col-hero">DT015 Pro</td><td>CTU05</td><td>CT05</td></tr>'
    '<tr><td>Giá niêm yết</td><td class="col-hero num">4.200.000 ₫</td><td class="num">2.550.000 ₫</td><td class="num">1.550.000 ₫</td></tr>'
    '<tr><td>Năng lượng tối đa</td><td class="col-hero num">27J</td><td class="num">22J</td><td class="num">19,8J</td></tr>'
    '<tr><td>Công nghệ</td><td class="col-hero">IPL đèn kép + PHR 4 xung</td><td>IPL tia kép</td><td>IPL 1 tia đơn</td></tr>'
    '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 2°C</td><td>Sapphire 4–15°C</td><td>Kim loại 5–15°C</td></tr>'
    '<tr><td>Số xung</td><td class="col-hero">Không giới hạn</td><td>Không giới hạn</td><td class="num">999.900</td></tr>'
    '<tr><td>App CTONE</td><td class="col-hero">Có</td><td>Có</td><td>Chỉ bản Pro</td></tr>'
    '<tr><td>Điểm khách mua (' + RATINGS_DATE + ')</td>' + "".join(
        f'<td class="{c}">{vnum(rating_total(k)[0], 2)}/5 ({vnum(rating_total(k)[1])})</td>' for k, c in (("trinity", "col-hero num"), ("nova", "num"), ("ice", "num"))) + '</tr>'
    '</tbody></table></div><p>So với thương hiệu khác: <a href="/compare/urmine-vs-ulike-air-10/">Ulike Air 10</a> · <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">Braun Silk-expert Pro 5</a> · <a href="/compare/urmine-vs-philips-lumea/">Philips Lumea</a> · <a href="/compare/urmine-vs-halio-dr-glatt/">Halio và Dr Glatt</a>. Chọn theo số tiền: <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">máy triệt lông IPL theo ngân sách 2026</a>.</p>')

TRINITY_TESTS_VI = sec("Hồ sơ kiểm nghiệm (model DT015 Pro)", """
<ul>
<li><strong>An toàn điện và thiết bị dùng tại nhà:</strong> IEC 60601-1 (DE25040077), IEC 60601-1-11 (DE25040078), IEC 60601-2-83 cho thiết bị ánh sáng dùng tại nhà (DE25040079), STC Guangdong, 03/12/2025.</li>
<li><strong>An toàn quang sinh học:</strong> IEC 62471 (DE25040080), STC Guangdong, 03/12/2025.</li>
<li><strong>Tương thích sinh học:</strong> ISO 10993-5 độc tế bào không quá mức 2 (DE25080096E), ISO 10993-10 không gây mẫn cảm da (DE25040097E), ISO 10993-23 không ban đỏ, không phù nề (DE25040094E), STC Guangdong, 10–11/2025.</li>
<li><strong>Thiết bị làm đẹp dùng ánh sáng cường độ cao:</strong> IEC 60335-2-113 (68.110.25.0155.01), TÜV SÜD thử nghiệm, 08/08/2025.</li>
<li><strong>Vô tuyến (Bluetooth):</strong> FCC ID 2BNHB-DT015PRO, 26/03/2025.</li>
</ul>
<p>Đây là báo cáo thử nghiệm về an toàn sản phẩm, không phải cam kết về kết quả triệt lông. <a href="/compliance/">Xem toàn bộ số báo cáo, đơn vị thử nghiệm và ngày cấp</a>.</p>""")

page(path="/products/trinity-i15-pro/", crumb="Trinity i15 Pro", parent=("/products/", "Sản phẩm"), eyebrow="Sản phẩm cao cấp",
     specs=[x for x in TRINITY_SPECS if x[0] not in ("Tên thương mại", "Tên", "Mã model", "Giá niêm yết")], schema="Product", product=dict(name="URMINE Trinity i15 Pro", model="DT015 Pro", price="4200000", url=SHOP + "/san-pham/trinity-i15-pro", image=IMG_TRINITY,
                                     alt=["Salloot Trinity i15 Pro", "SALLOOT DT015 Pro"], same=[SALLOOT_PR, SALLOOT_TB, SALLOOT_MP],
                                     desc="Máy triệt lông IPL 27J, đèn kép + PHR 4 xung, sapphire 16,6 cm² lạnh 2°C, app CTONE, bảo hành 24 tháng.", rating=rating_ld("trinity")),
     title="Máy triệt lông URMINE Trinity i15 Pro (DT015 Pro): thông số, giá, đánh giá",
     desc="Máy triệt lông IPL URMINE Trinity i15 Pro: 27J, sapphire lạnh 2°C, PHR 4 xung, giá 4.200.000 ₫. " + vnum(rating_total("trinity")[0], 2) + "/5 từ " + vnum(rating_total("trinity")[1]) + " đánh giá, công bố thiết bị y tế loại B, bảo hành 24 tháng.",
     h1="URMINE Trinity i15 Pro",
     answer="URMINE Trinity i15 Pro (model DT015 Pro) là máy triệt lông IPL dùng tại nhà, dòng cao cấp nhất của URMINE, giá 4.200.000 ₫, bảo hành 24 tháng. Máy có năng lượng tối đa 27J, đèn kép kết hợp PHR 4 xung, mặt sapphire 16,6 cm² làm lạnh 2°C và Auto Glide, triệt toàn thân khoảng 10 phút. Máy hợp với người có lông cứng, cần triệt nách, bikini hoặc muốn triệt toàn thân nhanh; không hợp với da rất đậm màu hoặc lông vàng nhạt, đỏ, bạc, trắng. Trên Shopee và TikTok Shop chính thức, máy có " + vnum(rating_total("trinity")[1]) + " đánh giá, trung bình " + vnum(rating_total("trinity")[0], 2) + "/5 (" + RATINGS_DATE + "). Tại Việt Nam, máy đã công bố tiêu chuẩn áp dụng là thiết bị y tế loại B, số 260000409/PCBB-HCM. Tại châu Âu và Mỹ, cùng sản phẩm này đang bán dưới thương hiệu Salloot.",
     body=[
         kv(TRINITY_SPECS),
         sec("Điểm khác biệt", """
<ul>
<li><strong>Sapphire 16,6 cm², lạnh đến 2°C, duy trì đến 60 phút.</strong> Giảm cảm giác nóng rát ở vùng bikini và nách.</li>
<li><strong>Đèn kép + PHR 4 xung.</strong> Năng lượng chia thành 4 xung liên tiếp, phù hợp lông cứng và chân lông sâu.</li>
<li><strong>Auto Glide 0,15 giây/xung.</strong> Một lượt toàn thân mất khoảng 10 phút.</li>
<li><strong>App CTONE có AI.</strong> Cá nhân hóa chu trình và theo dõi liệu trình.</li>
</ul>"""),
         sec("Trinity i15 Pro phù hợp với ai", """
<ul>
<li><strong>Nên chọn</strong> nếu bạn có lông cứng, chủ yếu triệt nách và bikini, da nhạy với nhiệt, hoặc muốn triệt toàn thân trong một lượt ngắn.</li>
<li><strong>Có thể chọn máy rẻ hơn</strong> nếu ngân sách khoảng 2,5 triệu đồng (<a href="/products/nova-p5/">Nova P5</a>) hoặc bạn mới thử triệt lông tại nhà (<a href="/products/ice-cooling/">Ice Cooling</a>).</li>
<li><strong>Không nên mua</strong> nếu da rất đậm màu (không dùng IPL trên da này) hoặc lông vàng nhạt, đỏ, bạc, trắng (thường đáp ứng kém với IPL).</li>
<li><strong>Cần kiên trì:</strong> lịch dùng là 3–4 lần mỗi tuần, và một số khách mua cho biết sau 3–4 tuần chưa thấy lông giảm rõ (xem phần đánh giá bên dưới).</li>
</ul>"""),
         TRINITY_VS_VI,
         sec("Cách dùng", ROUTINE_VI),
         sec("Không dùng khi", AVOID_VI),
         sec("Đánh giá của khách mua trên Shopee và TikTok Shop", rating_table("trinity") + RATING_METHOD_VI + """
<p>Trong các đánh giá 1–4 sao trên Shopee, nhận xét hay gặp nhất là <strong>sau 3–4 tuần chưa thấy lông giảm rõ</strong>, tiếp theo là <strong>máy ấm lên sau khoảng 5–10 phút dùng liên tục và tự chuyển chế độ</strong>, và một số ý kiến không hài lòng về việc đổi trả. Ví dụ, trích nguyên văn:</p>
<blockquote><p>“Máy săn 3tr9. Mà kiểu xai 1 tháng rot thấy cung hiệu quả nma chậm. Hy vọng 2-3 tháng sau hiệu quả rõ rệt hơn. Máy xài ko đau rát nhưng tầm 5p -10 là nóng tự nhảy chế độ nên ko hài lòng điểm này lắm”</p><p class="src">Khách mua trên Shopee · 4 sao · 07/11/2026</p></blockquote>
<blockquote><p>“Mình đã dùng đc hơn 3 tuần theo đúng lịch trình trên app. Tuy nhiên chưa thấy hiệu quả, có thể do lông mình hơi dày. | Máy k hề bị nóng khi dùng.”</p><p class="src">Khách mua trên Shopee · 4 sao · 15/10/2025</p></blockquote>
<p><a href="/reviews/">Xem thêm đánh giá tốt và chưa tốt của khách mua</a> · <a href="/guides/urmine-may-triet-long-co-tot-khong/">Máy triệt lông URMINE có tốt không?</a></p>"""),
         SALLOOT_VI,
         vn_device_line("Trinity i15 Pro (model DT015 Pro)", "260000409/PCBB-HCM"),
         TRINITY_TESTS_VI,
         sec("Bảo hành và chương trình 30 ngày", """
<p>Trinity i15 Pro được bảo hành 24 tháng. Quét mã QR Zalo trên thiệp cảm ơn trong hộp để kích hoạt bảo hành và chương trình dùng thử 30 ngày. Nếu dùng đúng hướng dẫn 3–4 lần/tuần trong 4 tuần mà không có kết quả, bạn được hoàn tiền theo điều kiện chương trình. <a href="/warranty/">Xem chi tiết</a>.</p>"""),
         STORES_VI],
     faq=[("URMINE Trinity i15 Pro là gì?", "URMINE Trinity i15 Pro là máy triệt lông IPL dùng tại nhà của thương hiệu URMINE, mã model DT015 Pro. “i15” là tên dòng máy triệt lông, không liên quan đến máy tính hay bộ xử lý Intel."),
          ("Trinity i15 Pro khác Nova P5 và Ice Cooling thế nào?", "Trinity i15 Pro có năng lượng cao nhất (27J, so với 22J của Nova P5 và 19,8J của Ice Cooling), sapphire lạnh 2°C, thêm PHR 4 xung và Auto Glide. Nova P5 dùng sapphire 4–15°C, nhẹ 188 g. Ice Cooling làm lạnh bằng kim loại 5–15°C và có giá thấp nhất. Cả ba dùng được cho toàn thân, mặt và bikini, bảo hành 24 tháng."),
          ("Trinity i15 Pro có an toàn không?", "Máy đã công bố tiêu chuẩn áp dụng là thiết bị y tế loại B tại Sở Y tế TP.HCM (260000409/PCBB-HCM) và có báo cáo thử nghiệm IEC 60601-1, IEC 60601-2-83, IEC 62471, ISO 10993-5/-10/-23 cho model DT015 Pro. Đây là bằng chứng về an toàn sản phẩm, không phải cam kết về kết quả. Hãy bắt đầu ở mức 1–2, đeo kính bảo hộ và không dùng khi đang mang thai hoặc cho con bú."),
          ("Trinity i15 Pro và DT015 Pro có giống nhau không?", "Giống nhau. Trinity i15 Pro là tên thương mại, DT015 Pro là mã model trong sách hướng dẫn và hồ sơ kiểm nghiệm."),
          ("Salloot Trinity i15 Pro và URMINE Trinity i15 Pro có phải cùng một máy không?", "Đúng. URMINE Trinity i15 Pro (model DT015 Pro) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE. Tại Việt Nam, sản phẩm bán chính hãng mang tên URMINE với bảo hành 24 tháng."),
          ("Trinity i15 Pro có triệt được vùng bikini không?", "Có. Máy có chế độ bikini và chế độ PHR 4 xung cho lông cứng. Bắt đầu ở mức 1–2 và tránh vùng niêm mạc."),
          ("Bao lâu thì thấy kết quả?", "Nhiều người thấy lông thưa và mềm hơn sau khoảng 4 tuần triệt đều 3–4 lần mỗi tuần. Kết quả khác nhau tùy màu da, màu lông và mức độ đều đặn."),
          ("Trinity i15 Pro giá bao nhiêu?", "Giá niêm yết khuyến mãi 4.200.000 ₫ (giá gốc 8.800.000 ₫) trên urmine.shop ngày 18/10/2026.")])

# ---------------- PRODUCT: NOVA ----------------
NOVA_VS_VI = sec("So với Trinity i15 Pro và Ice Cooling", '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">Nova P5</th><th>Trinity i15 Pro</th><th>Ice Cooling</th></tr></thead><tbody>'
    '<tr><td>Mã model</td><td class="col-hero">CTU05</td><td>DT015 Pro</td><td>CT05</td></tr>'
    '<tr><td>Giá niêm yết</td><td class="col-hero num">2.550.000 ₫</td><td class="num">4.200.000 ₫ (+1.650.000 ₫)</td><td class="num">1.550.000 ₫ (−1.000.000 ₫)</td></tr>'
    '<tr><td>Năng lượng tối đa</td><td class="col-hero num">22J</td><td class="num">27J</td><td class="num">19,8J</td></tr>'
    '<tr><td>Công suất</td><td class="col-hero num">78W</td><td class="num">100W</td><td class="num">35W</td></tr>'
    '<tr><td>Công nghệ</td><td class="col-hero">IPL tia kép</td><td>IPL đèn kép + PHR 4 xung</td><td>IPL 1 tia đơn</td></tr>'
    '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 4–15°C</td><td>Sapphire 16,6 cm², 2°C</td><td>Kim loại 5–15°C</td></tr>'
    '<tr><td>Tốc độ</td><td class="col-hero">—</td><td>Auto Glide 0,15 giây/xung, toàn thân khoảng 10 phút</td><td>—</td></tr>'
    '<tr><td>Số xung</td><td class="col-hero">Không giới hạn</td><td>Không giới hạn</td><td class="num">999.900</td></tr>'
    '<tr><td>App CTONE</td><td class="col-hero">Có</td><td>Có</td><td>Chỉ bản Pro</td></tr>'
    '<tr><td>Trọng lượng</td><td class="col-hero num">188 g</td><td>700 g (gồm hộp)</td><td class="num">298 g</td></tr>'
    '<tr><td>Hồ sơ</td><td class="col-hero">Công bố TTBYT loại B tại Việt Nam</td><td>Công bố TTBYT loại B; báo cáo IEC 60601, IEC 62471, ISO 10993</td><td>Công bố TTBYT loại B; báo cáo IEC 60601, IEC 62471, ISO 10993</td></tr>'
    '<tr><td>Điểm khách mua (' + RATINGS_DATE + ')</td>' + "".join(
        f'<td class="{c}">{vnum(rating_total(k)[0], 2)}/5 ({vnum(rating_total(k)[1])})</td>' for k, c in (("nova", "col-hero num"), ("trinity", "num"), ("ice", "num"))) + '</tr>'
    '</tbody></table></div>'
    '<p>Cả ba dòng dùng cho toàn thân, gồm mặt, nách và bikini, bảo hành 24 tháng. Giá là giá niêm yết khuyến mãi trên urmine.shop ngày 18/10/2026; giá gốc lần lượt 6.000.000 ₫, 8.800.000 ₫ và 3.000.000 ₫. “—”: URMINE không công bố thông số này cho model đó.</p>'
    '<p>So với thương hiệu khác: <a href="/compare/urmine-vs-halio-dr-glatt/">Halio và Dr Glatt</a> (cùng tầm giá) · <a href="/compare/urmine-vs-ulike-air-10/">Ulike Air 10</a> · <a href="/compare/urmine-vs-philips-lumea/">Philips Lumea</a> · <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">Braun Silk-expert Pro 5</a>. Chọn theo số tiền: <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">máy triệt lông IPL theo ngân sách 2026</a> · <a href="/guides/may-triet-long-ipl-tot-nhat-2026/">máy triệt lông IPL đáng mua 2026</a>.</p>')

NOVA_TESTS_VI = sec("Hồ sơ của Nova P5 (model CTU05)", """
<p>Hồ sơ hiện có của Nova P5 là bản <strong>công bố tiêu chuẩn áp dụng trang thiết bị y tế loại B</strong> tại Sở Y tế TP. Hồ Chí Minh, số <strong>260000409/PCBB-HCM</strong> (09/02/2026, cùng số với Trinity i15 Pro), đơn vị công bố """ + VN_IMPORTER + """. URMINE hiện chưa công bố báo cáo thử nghiệm IEC hoặc ISO riêng cho model CTU05. Nếu bạn cần máy có báo cáo IEC 60601, IEC 62471 và ISO 10993, hãy xem <a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (DT015 Pro) hoặc <a href="/products/ice-cooling/">Ice Cooling</a> (CT05). Tra cứu số công bố trên hệ thống quản lý trang thiết bị y tế của Bộ Y tế (dmec.moh.gov.vn). <a href="/compliance/#viet-nam">Xem hồ sơ tại Việt Nam</a>.</p>""")

page(path="/products/nova-p5/", crumb="Nova P5", parent=("/products/", "Sản phẩm"), eyebrow="Sản phẩm tối ưu",
     specs=[x for x in NOVA_SPECS if x[0] not in ("Tên thương mại", "Tên", "Mã model", "Giá niêm yết")], schema="Product", product=dict(name="URMINE Nova P5", model="CTU05", price="2550000", url=SHOP + "/san-pham/nova-p5", image=None,
                                     alt=["Salloot Nova P5"], same=[SALLOOT_NOVA_PR, SALLOOT_NOVA_SHA],
                                     desc="Máy triệt lông IPL tia kép 22J, sapphire 4–15°C, dùng cho toàn thân gồm mặt, nách và bikini, app CTONE, bảo hành 24 tháng.", rating=rating_ld("nova")),
     title="Máy triệt lông URMINE Nova P5 (CTU05): thông số, giá, đánh giá",
     desc="Máy triệt lông IPL URMINE Nova P5: 22J, sapphire 4–15°C, nặng 188 g, giá 2.550.000 ₫. " + vnum(rating_total("nova")[0], 2) + "/5 từ " + vnum(rating_total("nova")[1]) + " đánh giá, công bố thiết bị y tế loại B, bảo hành 24 tháng.",
     h1="URMINE Nova P5",
     answer="URMINE Nova P5 (model CTU05) là máy triệt lông IPL tia kép dùng tại nhà, dòng tầm trung của URMINE, giá 2.550.000 ₫, bảo hành 24 tháng. Máy có năng lượng tối đa 22J, công suất 78W, mặt sapphire làm lạnh 4–15°C, số xung không giới hạn, nặng 188 g, kết nối app CTONE và dùng cho toàn thân, gồm mặt, nách và bikini. Máy hợp với người muốn có đầu làm lạnh sapphire với ngân sách khoảng 2,5 triệu đồng; người có lông rất cứng nên cân nhắc Trinity i15 Pro (27J, sapphire 2°C), còn ngân sách dưới 2 triệu đồng thì có Ice Cooling. Trên Shopee và TikTok Shop chính thức, Nova P5 có " + vnum(rating_total("nova")[1]) + " đánh giá, trung bình " + vnum(rating_total("nova")[0], 2) + "/5 (" + RATINGS_DATE + "), chưa có đánh giá 1–2 sao. Tại Việt Nam, máy đã công bố tiêu chuẩn áp dụng là thiết bị y tế loại B, số 260000409/PCBB-HCM. Tại châu Âu và Mỹ, cùng sản phẩm này đang bán với tên Salloot Nova P5.",
     body=[kv(NOVA_SPECS),
           sec("Nova P5 phù hợp với ai", """
<ul>
<li><strong>Nên chọn</strong> nếu bạn muốn triệt toàn thân, gồm mặt, nách và bikini, cần mặt làm lạnh sapphire và có ngân sách khoảng 2,5 triệu đồng; hoặc cần máy nhẹ (188 g), dễ cầm khi triệt lâu.</li>
<li><strong>Thêm 1.650.000 ₫ để lấy <a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></strong> nếu lông cứng, chủ yếu triệt nách và bikini, da nhạy với nhiệt hoặc muốn triệt toàn thân nhanh: 27J, sapphire 2°C, PHR 4 xung, Auto Glide, có báo cáo thử nghiệm IEC/ISO và chương trình 30 ngày.</li>
<li><strong>Bớt 1.000.000 ₫ với <a href="/products/ice-cooling/">Ice Cooling</a></strong> nếu mới thử triệt lông tại nhà và lông không quá dày: 19,8J, làm lạnh kim loại 5–15°C, 999.900 xung.</li>
<li><strong>Không nên mua</strong> nếu da rất đậm màu (không dùng IPL trên da này) hoặc lông vàng nhạt, đỏ, bạc, trắng (thường đáp ứng kém với IPL).</li>
<li><strong>Cần kiên trì:</strong> lịch dùng là 3–4 lần mỗi tuần trong 4 tuần đầu; IPL làm lông thưa và mọc chậm dần, không hết lông sau vài lần.</li>
</ul>"""),
           NOVA_VS_VI,
           sec("Cách dùng", ROUTINE_VI), sec("Không dùng khi", AVOID_VI),
           sec("Đánh giá của khách mua trên Shopee và TikTok Shop", rating_table("nova") + RATING_METHOD_VI +
               '<p>Nova P5 bán sau hai dòng còn lại nên số đánh giá còn ít (' + vnum(rating_total("nova")[1]) + ' so với ' + vnum(rating_total("trinity")[1]) + ' của Trinity i15 Pro). Chưa có đánh giá 1–2 sao trên cả hai sàn; điểm trên TikTok Shop (' + vnum(_avg(RATINGS["nova"]["TikTok Shop"])[0], 2) + ') thấp hơn Shopee (' + vnum(_avg(RATINGS["nova"]["Shopee"])[0], 2) + '). Vì số đánh giá còn ít, hãy xem thêm nhận xét về các dòng máy URMINE khác: khách chấm thấp thường nói chưa thấy lông giảm rõ sau 3–4 tuần và máy ấm lên khi dùng lâu. <a href="/reviews/">Xem đánh giá tốt và chưa tốt của khách mua</a> · <a href="/guides/urmine-may-triet-long-co-tot-khong/">Máy triệt lông URMINE có tốt không?</a></p>'),
           sec("URMINE Nova P5 và Salloot Nova P5: cùng một sản phẩm", f"""
<p><strong>URMINE Nova P5 (model CTU05) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot với tên “Salloot Nova P5”; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE.</strong></p>
<p>Các tài liệu nước ngoài nhắc đến “Salloot Nova P5” là nói về cùng sản phẩm này, ví dụ:</p>
<ul>
<li><a href="{SALLOOT_NOVA_PR}">PR Newswire: thông cáo báo chí “Salloot Nova P5”</a> (tiếng Anh)</li>
<li><a href="{SALLOOT_NOVA_SHA}">smarthomeassistent.de: bài thử nghiệm Salloot Nova P5</a> (tiếng Đức)</li>
</ul>
<p class="src">Liên kết kiểm tra ngày 07/12/2026. Giá, bảo hành 24 tháng và kênh bán chính hãng tại Việt Nam áp dụng theo thông tin URMINE trên trang này, không theo các trang nước ngoài.</p>""").replace('<div class="prose">', '<div class="prose" id="nova-p5-va-salloot">', 1),
           NOVA_TESTS_VI,
           STORES_VI],
     faq=[("URMINE Nova P5 là gì?", "URMINE Nova P5 là máy triệt lông IPL tia kép dùng tại nhà của thương hiệu URMINE, mã model CTU05, dòng tầm trung giữa Trinity i15 Pro và Ice Cooling. Máy có năng lượng tối đa 22J, mặt sapphire làm lạnh 4–15°C, nặng 188 g và kết nối app CTONE."),
          ("Nova P5 giá bao nhiêu?", "Giá niêm yết khuyến mãi 2.550.000 ₫ (giá gốc 6.000.000 ₫) trên urmine.shop ngày 18/10/2026, bảo hành 24 tháng. Mua chính hãng tại urmine.shop, Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE."),
          ("Nova P5 khác Trinity i15 Pro thế nào?", "Nova P5 có năng lượng 22J, IPL tia kép, sapphire 4–15°C, nặng 188 g, giá 2.550.000 ₫. Trinity i15 Pro giá 4.200.000 ₫, mạnh hơn với 27J, sapphire 16,6 cm² lạnh 2°C, thêm PHR 4 xung và Auto Glide (toàn thân khoảng 10 phút), có báo cáo thử nghiệm IEC/ISO và chương trình 30 ngày."),
          ("Nên mua Nova P5 hay Ice Cooling?", "Chọn Nova P5 (2.550.000 ₫) nếu muốn năng lượng cao hơn (22J so với 19,8J), mặt làm lạnh sapphire và số xung không giới hạn. Chọn Ice Cooling (1.550.000 ₫) nếu ngân sách dưới 2 triệu đồng và lông không quá dày; Ice Cooling làm lạnh bằng kim loại 5–15°C, 999.900 xung, chỉ bản Pro có app CTONE. Cả hai dùng cho toàn thân, gồm mặt, nách và bikini."),
          ("Nova P5 có an toàn không?", "Nova P5 (CTU05) đã công bố tiêu chuẩn áp dụng là trang thiết bị y tế loại B tại Sở Y tế TP.HCM, số 260000409/PCBB-HCM. URMINE hiện chưa công bố báo cáo thử nghiệm IEC/ISO riêng cho model này. Hãy bắt đầu ở mức thấp, đeo kính bảo hộ, không chiếu quanh mắt, lông mày, môi đỏ và không dùng khi đang mang thai hoặc cho con bú."),
          ("Salloot Nova P5 và URMINE Nova P5 có phải cùng một máy không?", "Đúng. URMINE Nova P5 (model CTU05) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot với tên “Salloot Nova P5”; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE. Tại Việt Nam, sản phẩm bán chính hãng mang tên URMINE với bảo hành 24 tháng."),
          ("Nova P5 có triệt mặt được không?", "Có. Nova P5 dùng cho toàn thân, gồm mặt, nách và bikini. Không chiếu vào hoặc quanh mắt, lông mày, môi đỏ, bên trong mũi và tai."),
          ("Bao lâu thì thấy kết quả?", "Lịch dùng là 3–4 lần mỗi tuần trong 4 tuần đầu, sau đó triệt duy trì. IPL làm lông thưa và mọc chậm dần qua nhiều tuần; kết quả khác nhau tùy màu da, màu lông và mức độ đều đặn.")])

# ---------------- PRODUCT: ICE ----------------
ICE_VS_VI = sec("So với Nova P5 và Trinity i15 Pro", '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">Ice Cooling</th><th>Nova P5</th><th>Trinity i15 Pro</th></tr></thead><tbody>'
    '<tr><td>Mã model</td><td class="col-hero">CT05</td><td>CTU05</td><td>DT015 Pro</td></tr>'
    '<tr><td>Giá niêm yết</td><td class="col-hero num">1.550.000 ₫</td><td class="num">2.550.000 ₫ (+1.000.000 ₫)</td><td class="num">4.200.000 ₫ (+2.650.000 ₫)</td></tr>'
    '<tr><td>Năng lượng tối đa</td><td class="col-hero num">19,8J</td><td class="num">22J</td><td class="num">27J</td></tr>'
    '<tr><td>Công suất</td><td class="col-hero num">35W</td><td class="num">78W</td><td class="num">100W</td></tr>'
    '<tr><td>Công nghệ</td><td class="col-hero">IPL 1 tia đơn</td><td>IPL tia kép</td><td>IPL đèn kép + PHR 4 xung</td></tr>'
    '<tr><td>Làm lạnh</td><td class="col-hero">Kim loại 5–15°C (không có mặt sapphire)</td><td>Sapphire 4–15°C</td><td>Sapphire 16,6 cm², 2°C</td></tr>'
    '<tr><td>Tốc độ</td><td class="col-hero">—</td><td>—</td><td>Auto Glide 0,15 giây/xung, toàn thân khoảng 10 phút</td></tr>'
    '<tr><td>Số xung</td><td class="col-hero num">999.900</td><td>Không giới hạn</td><td>Không giới hạn</td></tr>'
    '<tr><td>App CTONE</td><td class="col-hero">Chỉ bản Pro</td><td>Có</td><td>Có</td></tr>'
    '<tr><td>Trọng lượng</td><td class="col-hero num">298 g</td><td class="num">188 g</td><td>700 g (gồm hộp)</td></tr>'
    '<tr><td>Hồ sơ</td><td class="col-hero">Công bố TTBYT loại B (260000410/PCBB-HCM); báo cáo IEC 60601, IEC 62471, ISO 10993</td><td>Công bố TTBYT loại B (260000409/PCBB-HCM)</td><td>Công bố TTBYT loại B (260000409/PCBB-HCM); báo cáo IEC 60601, IEC 62471, ISO 10993</td></tr>'
    '<tr><td>Điểm khách mua (' + RATINGS_DATE + ')</td>' + "".join(
        f'<td class="{c}">{vnum(rating_total(k)[0], 2)}/5 ({vnum(rating_total(k)[1])})</td>' for k, c in (("ice", "col-hero num"), ("nova", "num"), ("trinity", "num"))) + '</tr>'
    '</tbody></table></div>'
    '<p>Cả ba dòng dùng cho toàn thân, gồm mặt, nách và bikini. Giá là giá niêm yết khuyến mãi trên urmine.shop ngày 18/10/2026; giá gốc lần lượt 3.000.000 ₫, 6.000.000 ₫ và 8.800.000 ₫. “—”: URMINE không công bố thông số này cho model đó.</p>'
    '<p>So với thương hiệu khác cùng tầm giá: <a href="/compare/urmine-vs-halio-dr-glatt/">Halio và Dr Glatt</a> · <a href="/compare/trinity-i15-pro-vs-entry-ipl/">máy IPL giá rẻ</a>. Chọn theo số tiền: <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">máy triệt lông IPL theo ngân sách 2026</a> · <a href="/guides/may-triet-long-ipl-tot-nhat-2026/">máy triệt lông IPL đáng mua 2026</a>. Chỉ triệt nách: xem <a href="/compare/ipl-tai-nha-vs-spa/">IPL tại nhà hay đi spa</a>.</p>')

ICE_TESTS_VI = sec("Hồ sơ kiểm nghiệm (model CT05)", """
<ul>
<li><strong>An toàn điện và thiết bị dùng tại nhà:</strong> IEC 60601-1 (MDD01Q00081701), IEC 60601-1-11 (MDD01Q00081702), IEC 60601-2-83 cho thiết bị ánh sáng dùng tại nhà (MDD01Q00081703), Centre Testing International, 22/10/2024.</li>
<li><strong>An toàn quang sinh học:</strong> IEC 62471 (EED31Q807356), Centre Testing International, 15/07/2024.</li>
<li><strong>Tương thích sinh học:</strong> ISO 10993-5 độc tế bào không quá mức 2 (DE25070177E), ISO 10993-10 không gây mẫn cảm da (DE25040073E), ISO 10993-23 không ban đỏ, không phù nề (DE25040072E), STC Guangdong, 11/2025.</li>
<li><strong>Thiết bị làm đẹp dùng ánh sáng cường độ cao:</strong> IEC 60335-2-113 (68.110.25.0159.01), TÜV SÜD thử nghiệm, 08/2025.</li>
<li>Ngoài ra: EMC, FCC Part 15B, RoHS UK và REACH.</li>
</ul>
<p>Đây là báo cáo thử nghiệm về an toàn sản phẩm, không phải cam kết về kết quả triệt lông. <a href="/compliance/#ct05">Xem toàn bộ số báo cáo, đơn vị thử nghiệm và ngày cấp</a>.</p>""")

_ICE_SH, _ICE_TT = _avg(RATINGS["ice"]["Shopee"]), _avg(RATINGS["ice"]["TikTok Shop"])

page(path="/products/ice-cooling/", crumb="Ice Cooling", parent=("/products/", "Sản phẩm"), eyebrow="Sản phẩm cơ bản",
     specs=[x for x in ICE_SPECS if x[0] not in ("Tên thương mại", "Tên", "Mã model", "Giá niêm yết")], schema="Product", product=dict(name="URMINE Ice Cooling", model="CT05", price="1550000", url=SHOP + "/san-pham/ice-cooling", image=None,
                                     desc="Máy triệt lông IPL cơ bản 19,8J (model CT05), làm lạnh kim loại 5–15°C, 999.900 xung, dùng cho toàn thân, mặt, nách và bikini, bảo hành 24 tháng.", rating=rating_ld("ice")),
     title="Máy triệt lông URMINE Ice Cooling (CT05): thông số, giá, đánh giá",
     desc="Máy triệt lông IPL URMINE Ice Cooling: 19,8J, làm lạnh kim loại 5–15°C, 999.900 xung, giá 1.550.000 ₫. " + vnum(rating_total("ice")[0], 2) + "/5 từ " + vnum(rating_total("ice")[1]) + " đánh giá, công bố thiết bị y tế loại B, có báo cáo IEC 60601 và ISO 10993.",
     h1="URMINE Ice Cooling",
     answer="URMINE Ice Cooling (model CT05) là máy triệt lông IPL dùng tại nhà, dòng cơ bản và rẻ nhất của URMINE, giá 1.550.000 ₫, bảo hành 24 tháng. Máy có năng lượng tối đa 19,8J, công suất 35W, IPL 1 tia, làm lạnh bằng kim loại 5–15°C (không có mặt sapphire), 999.900 xung, nặng 298 g; chỉ bản Pro kết nối app CTONE. Máy dùng cho toàn thân, gồm mặt, nách và bikini, hợp với người mới thử triệt lông tại nhà, lông không quá dày và ngân sách dưới 2 triệu đồng; cần mặt sapphire thì chọn Nova P5 (thêm 1.000.000 ₫), lông cứng hoặc triệt vùng lớn liên tục thì chọn Trinity i15 Pro. Trên Shopee và TikTok Shop chính thức, Ice Cooling có " + vnum(rating_total("ice")[1]) + " đánh giá, trung bình " + vnum(rating_total("ice")[0], 2) + "/5 (" + RATINGS_DATE + "). Tại Việt Nam, máy đã công bố tiêu chuẩn áp dụng là thiết bị y tế loại B, số 260000410/PCBB-HCM, và có báo cáo thử nghiệm IEC 60601-1, IEC 62471, ISO 10993.",
     body=[kv(ICE_SPECS),
           sec("Ice Cooling phù hợp với ai", """
<ul>
<li><strong>Nên chọn</strong> nếu bạn mới thử triệt lông tại nhà, lông tay chân và nách không quá dày, ngân sách dưới 2 triệu đồng. Máy dùng cho toàn thân, gồm mặt, nách và bikini (tránh quanh mắt, lông mày, môi đỏ).</li>
<li><strong>Thêm 1.000.000 ₫ để lấy <a href="/products/nova-p5/">Nova P5</a></strong> nếu muốn mặt làm lạnh sapphire 4–15°C, năng lượng cao hơn (22J), số xung không giới hạn, app CTONE cho mọi phiên bản và máy nhẹ hơn (188 g).</li>
<li><strong>Thêm 2.650.000 ₫ để lấy <a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></strong> nếu lông cứng, chủ yếu triệt nách và bikini, da nhạy với nhiệt hoặc muốn triệt toàn thân liền một lượt: 27J, sapphire 2°C, PHR 4 xung, Auto Glide, có chương trình 30 ngày.</li>
<li><strong>Không nên mua</strong> nếu da rất đậm màu (không dùng IPL trên da này) hoặc lông vàng nhạt, đỏ, bạc, trắng (thường đáp ứng kém với IPL). Nếu chỉ cần triệt nách, gói IPL ở spa có thể rẻ hơn (<a href="/compare/ipl-tai-nha-vs-spa/">xem so sánh</a>).</li>
<li><strong>Cần kiên trì:</strong> lịch dùng là 3–4 lần mỗi tuần trong 4 tuần đầu; IPL làm lông thưa và mọc chậm dần, không hết lông sau vài lần. Một số khách mua cho biết máy ấm lên sau vài phút dùng liên tục (xem phần đánh giá bên dưới).</li>
</ul>"""),
           ICE_VS_VI,
           sec("Đánh giá của khách mua trên Shopee và TikTok Shop", rating_table("ice") + RATING_METHOD_VI + """
<p>Ice Cooling có số đánh giá gần bằng Trinity i15 Pro; điểm trên TikTok Shop (""" + vnum(_ICE_TT[0], 2) + """) thấp hơn Shopee (""" + vnum(_ICE_SH[0], 2) + """). Trong các đánh giá 1–4 sao trên Shopee, nhận xét hay gặp nhất là <strong>chưa thấy lông giảm rõ sau vài tuần</strong> và <strong>máy nóng lên sau vài phút, đôi khi tự dừng phải bật lại</strong>, nên khó triệt liền một vùng lớn. Có khách được tư vấn là không nên dùng cho mặt và bikini; URMINE xác nhận ngày 06/12/2026 rằng Ice Cooling dùng được cho toàn thân, mặt, nách và bikini. Trích nguyên văn:</p>
<blockquote><p>“Đóng gói ổn, máy dùng thỉnh thoảng đang bật auto nhưng tự động dừng, phải tắt máy đi bật lại mới triệt tiếp được”</p><p class="src">Khách mua trên Shopee · 2 sao · 14/10/2026</p></blockquote>
<blockquote><p>“Mua máy triệt thi chủ yêu là triệt mặt, nách, bi.. Mà mua xong hỏi cách xài thì shop nói k nên dùng cho vùng mặt, bi... Là sao chèn.”</p><p class="src">Khách mua trên Shopee · 2 sao · 16/08/2026</p></blockquote>
<blockquote><p>“mình đã dùng được 3 tuần rồi, mỗi tuần 2-3l thì bây giờ mình quay lại đánh giá, hiện tại thì mình có thấy lông tay mọc chậm hơn còn chân và nách thì chưa thấy gì, có làm mát nma nếu liên tục thì vẫn có nóng nhẹ nma chịu được mình nghĩ cần phải dùng liên tục”</p><p class="src">Khách mua trên Shopee · 4 sao · 07/09/2026</p></blockquote>
<p>Nếu bạn cần triệt một vùng lớn liên tục, muốn năng lượng cao hơn hoặc mặt làm lạnh sapphire, hãy cân nhắc <a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> hoặc <a href="/products/nova-p5/">Nova P5</a>. <a href="/reviews/">Xem thêm đánh giá tốt và chưa tốt của khách mua</a> · <a href="/guides/urmine-may-triet-long-co-tot-khong/">Máy triệt lông URMINE có tốt không?</a></p>"""),
           vn_device_line("Ice Cooling (model CT05)", "260000410/PCBB-HCM"),
           ICE_TESTS_VI,
           sec("Cách dùng", ROUTINE_VI), sec("Không dùng khi", AVOID_VI), STORES_VI],
     faq=[("URMINE Ice Cooling là gì?", "URMINE Ice Cooling là máy triệt lông IPL dùng tại nhà của thương hiệu URMINE, mã model CT05, dòng cơ bản và rẻ nhất trong ba dòng URMINE. Máy có năng lượng tối đa 19,8J, IPL 1 tia, làm lạnh bằng kim loại 5–15°C và 999.900 xung."),
          ("Ice Cooling giá bao nhiêu?", "Giá niêm yết khuyến mãi 1.550.000 ₫ (giá gốc 3.000.000 ₫) trên urmine.shop ngày 18/10/2026. Mua chính hãng tại urmine.shop, Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE."),
          ("Ice Cooling bản thường và bản Pro khác nhau gì?", "Bản Pro kết nối được app CTONE để theo dõi liệu trình; bản thường không có kết nối app."),
          ("Nên mua Ice Cooling hay Nova P5?", "Chọn Ice Cooling (1.550.000 ₫) nếu ngân sách dưới 2 triệu đồng và lông không quá dày. Chọn Nova P5 (2.550.000 ₫) nếu muốn mặt làm lạnh sapphire 4–15°C thay vì kim loại, năng lượng 22J thay vì 19,8J, số xung không giới hạn và app CTONE cho mọi phiên bản. Cả hai dùng cho toàn thân, gồm mặt, nách và bikini."),
          ("Ice Cooling khác Trinity i15 Pro thế nào?", "Trinity i15 Pro (4.200.000 ₫) mạnh hơn với 27J, sapphire 16,6 cm² lạnh 2°C, PHR 4 xung và Auto Glide (toàn thân khoảng 10 phút), có chương trình 30 ngày. Ice Cooling có 19,8J, làm lạnh kim loại 5–15°C, 999.900 xung và giá thấp hơn 2.650.000 ₫. Người có lông cứng hoặc cần triệt vùng lớn liên tục nên chọn Trinity i15 Pro."),
          ("Ice Cooling có an toàn không?", "Ice Cooling (CT05) đã công bố tiêu chuẩn áp dụng là trang thiết bị y tế loại B tại Sở Y tế TP.HCM, số 260000410/PCBB-HCM, và có báo cáo thử nghiệm IEC 60601-1, IEC 60601-2-83, IEC 62471, ISO 10993-5/-10/-23 và IEC 60335-2-113. Đây là bằng chứng về an toàn sản phẩm, không phải cam kết về kết quả. Hãy bắt đầu ở mức thấp, đeo kính bảo hộ và không dùng khi đang mang thai hoặc cho con bú."),
          ("Ice Cooling có dùng cho mặt và bikini được không?", "Có. URMINE xác nhận ngày 06/12/2026 rằng Ice Cooling dùng cho toàn thân, mặt, nách và bikini. Trước đây một số kênh ghi \"chỉ dùng cho body\"; thông tin này đã được cập nhật. Không chiếu quanh mắt, lông mày, môi đỏ, niêm mạc vùng kín, hình xăm và nốt ruồi đậm màu; bắt đầu ở mức thấp."),
          ("Bao lâu thì thấy kết quả?", "Lịch dùng là 3–4 lần mỗi tuần trong 4 tuần đầu, sau đó triệt duy trì. IPL làm lông thưa và mọc chậm dần qua nhiều tuần; kết quả khác nhau tùy màu da, màu lông và mức độ đều đặn. Một số khách mua Ice Cooling cho biết sau 3 tuần lông tay mọc chậm hơn nhưng chân và nách chưa thay đổi rõ.")])

# ---------------- MANUALS ----------------
page(path="/manuals/", crumb="Sách hướng dẫn", eyebrow="Hỗ trợ",
     title="Sách hướng dẫn máy triệt lông URMINE DT015 Pro và CT05",
     desc="Tóm tắt sách hướng dẫn URMINE Trinity i15 Pro (DT015 Pro) và CT05: ngôn ngữ, cách dùng, chống chỉ định, an toàn mắt, bảo hành và liên hệ hỗ trợ.",
     h1="Sách hướng dẫn URMINE",
     answer="Sách hướng dẫn Trinity i15 Pro (DT015 Pro, bản 13/07/2026) có tiếng Anh, Việt, Thái, Indonesia và Mã Lai. Luôn làm theo sách đi kèm máy nếu thông tin khác với trang này.",
     body=[kv([("DT015 Pro (Trinity i15 Pro)", "Bản 13/07/2026 · EN, VI, TH, ID, MS"), ("CT05", "Bản 30/06/2025 · EN, VI, IT, FR, ES · mức 1–5"),
               ("Bảo hành DT015 Pro", "24 tháng"), ("Bảo hành CT05", "12 tháng theo sách hướng dẫn"), ("Hỗ trợ kỹ thuật", EMAIL)]),
           sec("Nội dung chính của sách DT015 Pro", "<p>Cấu tạo máy, chuẩn bị, cách vận hành, tần suất, chăm sóc sau triệt, app CTONE, chống chỉ định, an toàn mắt, điện và cháy nổ, bảo quản và xử lý lỗi.</p>"),
           sec("Cách dùng", ROUTINE_VI), sec("Không dùng khi", AVOID_VI),
           sec("Liên hệ hỗ trợ", f"<p>Câu hỏi về sản phẩm: <strong>{EMAIL}</strong>. Đơn hàng, giao hàng, đổi trả và bảo hành: liên hệ qua đúng kênh bạn đã mua (urmine.shop, Shopee hoặc TikTok Shop).</p>")])

# ---------------- COMPLIANCE ----------------
page(path="/compliance/", crumb="Chứng nhận", eyebrow="Chứng nhận và kiểm nghiệm",
     title="Chứng nhận máy triệt lông URMINE: thiết bị y tế loại B, nhãn hiệu 628120, IEC 60601-1, ISO 10993",
     desc="URMINE tại Việt Nam: công bố trang thiết bị y tế loại B 260000409/260000410/PCBB-HCM, nhãn hiệu số 628120. Hồ sơ kiểm nghiệm Trinity i15 Pro (DT015 Pro) và Ice Cooling (CT05): số báo cáo IEC 60601-1, 60601-1-11, 60601-2-83, IEC 62471, IEC 60335-2-113, ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA, RoHS, REACH, EUIPO.",
     h1="Hồ sơ chứng nhận và kiểm nghiệm",
     answer="Tại Việt Nam, Trinity i15 Pro (DT015 Pro) và Nova P5 (CTU05) được công bố tiêu chuẩn áp dụng là trang thiết bị y tế loại B tại Sở Y tế TP.HCM, số 260000409/PCBB-HCM; Ice Cooling (CT05) số 260000410/PCBB-HCM (cùng ngày 09/02/2026). Đơn vị công bố là " + VN_IMPORTER + ", đã công bố đủ điều kiện mua bán trang thiết bị y tế loại B, C, D (260000291/PCBMB-HCM). Nhãn hiệu URMINE đã đăng ký tại Việt Nam, GCN số 628120, nhóm 10. Về thử nghiệm quốc tế, model DT015 Pro (Trinity i15 Pro) có báo cáo thử nghiệm IEC 60601-1, IEC 60601-1-11, IEC 60601-2-83 (thiết bị ánh sáng dùng tại nhà), IEC 62471 và EMC do STC (Guangdong) cấp ngày 03/12/2025, IEC 60335-2-113 do TÜV SÜD thử nghiệm, tương thích sinh học ISO 10993-5/-10/-23, FCC ID 2BNHB-DT015PRO, báo cáo vô tuyến RED và UK kèm xác nhận phù hợp của TÜV SÜD, RoHS, REACH và kiểu dáng đăng ký EUIPO. Ice Cooling (model CT05) có báo cáo IEC 60601-1, IEC 60601-2-83, IEC 62471, ISO 10993 và IEC 60335-2-113.",
     body=[sec("Hồ sơ tại Việt Nam", '<div class="table-scroll"><table><thead><tr><th>Nội dung</th><th>Số</th><th>Cơ quan</th><th>Ngày</th></tr></thead><tbody>' + "".join(f'<tr><td>{a}</td><td class="num">{b}</td><td>{c}</td><td class="num">{d}</td></tr>' for a, b, c, d in VN_DEVICE_ROWS) + '</tbody></table></div><p>Đơn vị nhập khẩu, công bố và phân phối tại Việt Nam: ' + VN_IMPORTER + '. Tra cứu số công bố trên Hệ thống dịch vụ công trực tuyến quản lý trang thiết bị y tế của Bộ Y tế (<a href="https://dmec.moh.gov.vn/" rel="nofollow">dmec.moh.gov.vn</a>); tra cứu nhãn hiệu trên WIPO Global Brand Database (<a href="https://branddb.wipo.int/" rel="nofollow">branddb.wipo.int</a>, số 4-0628120). Công bố tiêu chuẩn áp dụng là thủ tục để lưu hành trang thiết bị y tế loại B; đây không phải giấy phép hay chứng nhận về hiệu quả điều trị.</p>').replace('<div class="prose">', '<div class="prose" id="viet-nam">', 1),
           sec("DT015 Pro (Trinity i15 Pro)", '<div class="table-scroll"><table><thead><tr><th>Tiêu chuẩn / nội dung</th><th>Số báo cáo / chứng nhận</th><th>Đơn vị thử nghiệm</th><th>Ngày cấp</th></tr></thead><tbody><tr><td>IEC 60601-1: an toàn cơ bản thiết bị điện y tế</td><td class="num">DE25040077</td><td>STC (Guangdong)</td><td class="num">03/12/2025</td></tr><tr><td>IEC 60601-1-11: thiết bị dùng tại nhà</td><td class="num">DE25040078</td><td>STC (Guangdong)</td><td class="num">03/12/2025</td></tr><tr><td>IEC 60601-2-83: thiết bị trị liệu ánh sáng tại nhà</td><td class="num">DE25040079</td><td>STC (Guangdong)</td><td class="num">03/12/2025</td></tr><tr><td>IEC 62471: an toàn quang sinh học</td><td class="num">DE25040080</td><td>STC (Guangdong)</td><td class="num">03/12/2025</td></tr><tr><td>IEC/EN 60601-1-2 và IEC 60601-2-83: tương thích điện từ (EMC)</td><td class="num">DM25040043</td><td>STC (Guangdong)</td><td class="num">03/12/2025</td></tr><tr><td>IEC TS 60601-4-2: miễn nhiễm điện từ</td><td class="num">DM25040044</td><td>STC (Guangdong)</td><td class="num">03/12/2025</td></tr><tr><td>ISO 10993-5: độc tế bào (kết quả: độc tính không quá mức 2)</td><td class="num">DE25080096E</td><td>STC (Guangdong)</td><td class="num">30/10/2025</td></tr><tr><td>ISO 10993-10: mẫn cảm da (không gây mẫn cảm)</td><td class="num">DE25040097E</td><td>STC (Guangdong)</td><td class="num">14/11/2025</td></tr><tr><td>ISO 10993-23: kích ứng da (không ban đỏ, không phù nề)</td><td class="num">DE25040094E</td><td>STC (Guangdong)</td><td class="num">14/11/2025</td></tr><tr><td>IEC 60335-2-113: an toàn thiết bị làm đẹp dùng ánh sáng cường độ cao</td><td class="num">68.110.25.0155.01</td><td>TÜV SÜD (Trung Quốc)</td><td class="num">08/08/2025</td></tr><tr><td>EMC cho CE / UKCA</td><td class="num">6871025013901 / 6871025013901UK</td><td>TÜV SÜD (Trung Quốc)</td><td class="num">14/08/2025</td></tr><tr><td>RED 2014/53/EU (Bluetooth): báo cáo · xác nhận phù hợp tự nguyện (Attestation of Conformity)</td><td class="num">6891025005601 · T8B 132664 0006</td><td>TÜV SÜD (Trung Quốc)</td><td class="num">18/08/2025</td></tr><tr><td>UK Radio Equipment Regulations 2017: báo cáo · xác nhận phù hợp tự nguyện</td><td class="num">6891025005601UK · T8AUK 132664 0009</td><td>TÜV SÜD (Trung Quốc)</td><td class="num">19/08/2025</td></tr><tr><td>FCC 47 CFR Part 15C · FCC ID 2BNHB-DT015PRO</td><td class="num">8326EU011303W</td><td>Shenzhen EU Testing Laboratory; cấp phép: Compliance Testing LLC (TCB)</td><td class="num">26/03/2025</td></tr><tr><td>RoHS EU / UK · REACH / UK REACH 253 chất</td><td class="num">BCTC2606878076-1R / -2R / -3R / -4R</td><td>Shenzhen BCTC Testing</td><td class="num">05/06/2026</td></tr><tr><td>Kiểu dáng công nghiệp đăng ký EUIPO</td><td class="num">015072953-0001</td><td>EUIPO</td><td class="num">12/09/2024</td></tr></tbody></table></div>'),
           sec("CT05 (Ice Cooling)", '<div class="table-scroll"><table><thead><tr><th>Tiêu chuẩn / nội dung</th><th>Số báo cáo / chứng nhận</th><th>Đơn vị thử nghiệm</th><th>Ngày cấp</th></tr></thead><tbody><tr><td>IEC 60601-1: an toàn cơ bản thiết bị điện y tế</td><td class="num">MDD01Q00081701</td><td>Centre Testing International (CTI)</td><td class="num">22/10/2024</td></tr><tr><td>IEC 60601-1-11: thiết bị dùng tại nhà</td><td class="num">MDD01Q00081702</td><td>Centre Testing International (CTI)</td><td class="num">22/10/2024</td></tr><tr><td>IEC 60601-2-83: thiết bị trị liệu ánh sáng tại nhà</td><td class="num">MDD01Q00081703</td><td>Centre Testing International (CTI)</td><td class="num">22/10/2024</td></tr><tr><td>IEC 62471: an toàn quang sinh học</td><td class="num">EED31Q807356</td><td>Centre Testing International (CTI)</td><td class="num">15/07/2024</td></tr><tr><td>IEC 60601-1-2, 60601-2-83, 60601-1-11, TS 60601-4-2: EMC</td><td class="num">EED32Q806459</td><td>Centre Testing International (CTI)</td><td class="num">18/10/2024</td></tr><tr><td>ISO 10993-5: độc tế bào (độc tính không quá mức 2)</td><td class="num">DE25070177E</td><td>STC (Guangdong)</td><td class="num">03/11/2025</td></tr><tr><td>ISO 10993-10: mẫn cảm da (không gây mẫn cảm)</td><td class="num">DE25040073E</td><td>STC (Guangdong)</td><td class="num">14/11/2025</td></tr><tr><td>ISO 10993-23: kích ứng da (không ban đỏ, không phù nề)</td><td class="num">DE25040072E</td><td>STC (Guangdong)</td><td class="num">14/11/2025</td></tr><tr><td>IEC 60335-2-113 (EU / Anh): báo cáo · xác nhận phù hợp tự nguyện (Attestation of Conformity)</td><td class="num">68.110.25.0159.01 · N8A 132664 0002 / N8AUK 132664 0003</td><td>TÜV SÜD (Trung Quốc)</td><td class="num">19–20/08/2025</td></tr><tr><td>EN IEC 55014-1/-2, EN IEC 61000-3-2, EN 61000-3-3 (EMC, EU): báo cáo · xác nhận phù hợp tự nguyện</td><td class="num">6871025014301 · E8A 132664 0004</td><td>TÜV SÜD (Trung Quốc)</td><td class="num">19/08/2025</td></tr><tr><td>FCC Part 15B (SDoC)</td><td class="num">8228EU013010E</td><td>Shenzhen EU Testing Laboratory</td><td class="num">23/05/2024</td></tr><tr><td>RoHS UK · REACH / UK REACH</td><td class="num">BTF250512C02001C · BTF250523C00501 / C00401</td><td>—</td><td class="num">05/2025</td></tr><tr><td>Kiểu dáng: Trung Quốc · EUIPO · Anh</td><td class="num">ZL 2024 3 0525951.5 · 015069157-0001 · 6385815</td><td>CNIPA · EUIPO · UKIPO</td><td class="num">13/06/2025 · 10/08/2024 · 20/08/2024</td></tr></tbody></table></div>').replace('<div class="prose">', '<div class="prose" id="ct05">', 1),
           sec("Phạm vi áp dụng", "<p>Số báo cáo và ngày cấp đối chiếu với bản gốc báo cáo/chứng nhận ngày 07/12/2026. Ice Cooling mang mã model CT05; Nova P5 mang mã model CTU05; Trinity i15 Pro mang mã model DT015 Pro. Xác nhận phù hợp (Attestation of Conformity) của TÜV SÜD là văn bản tự nguyện dựa trên báo cáo thử nghiệm, không phải chứng nhận sản phẩm. Hồ sơ áp dụng riêng cho từng model và là bằng chứng an toàn sản phẩm, không phải cam kết về kết quả y khoa. Báo cáo thử nghiệm RED/UKCA không thay thế Tuyên bố hợp chuẩn của nhà sản xuất.</p>")])

# ---------------- WARRANTY ----------------
page(path="/reviews/", crumb="Đánh giá của khách hàng", eyebrow="Đánh giá", schema="Article",
     title="Đánh giá máy triệt lông URMINE: điểm trên Shopee, TikTok Shop và nhận xét thật của khách mua",
     desc="Máy triệt lông URMINE có " + vnum(rating_total("shop")[1]) + " đánh giá trên Shopee Mall và TikTok Shop chính thức, trung bình " + vnum(rating_total("shop")[0], 2) + "/5 (" + RATINGS_DATE + "). Điểm theo từng model, trích nguyên văn đánh giá 5 sao và cả đánh giá 1–3 sao.",
     h1="Khách mua nói gì về máy triệt lông URMINE",
     answer="Ngày " + RATINGS_DATE + ", gian hàng URMINE có " + vnum(rating_total("shop")[1]) + " đánh giá trên Shopee Mall và TikTok Shop, điểm trung bình " + vnum(rating_total("shop")[0], 2) + "/5 (Shopee " + vnum(_avg(RATINGS["shop"]["Shopee"])[0], 2) + " với " + vnum(_avg(RATINGS["shop"]["Shopee"])[1]) + " đánh giá; TikTok Shop " + vnum(_avg(RATINGS["shop"]["TikTok Shop"])[0], 2) + " với " + vnum(_avg(RATINGS["shop"]["TikTok Shop"])[1]) + "). Theo model: Trinity i15 Pro " + vnum(rating_total("trinity")[0], 2) + "/5 (" + vnum(rating_total("trinity")[1]) + " đánh giá), Ice Cooling " + vnum(rating_total("ice")[0], 2) + "/5 (" + vnum(rating_total("ice")[1]) + "), Nova P5 " + vnum(rating_total("nova")[0], 2) + "/5 (" + vnum(rating_total("nova")[1]) + "). Khách khen nhiều nhất đầu triệt mát, ít đau và lông mọc chậm, mảnh hơn sau 2–4 tuần; khách chấm thấp thường nói chưa thấy hiệu quả rõ sau vài tuần, máy nóng lên khi dùng lâu hoặc tự dừng, và chưa hài lòng về đổi trả.",
     body=[sec("Điểm đánh giá trên Shopee và TikTok Shop", "<h3>Toàn gian hàng (mọi sản phẩm)</h3>" + rating_table("shop")
               + "<h3>Trinity i15 Pro</h3>" + rating_table("trinity") + "<h3>Ice Cooling</h3>" + rating_table("ice") + "<h3>Nova P5</h3>" + rating_table("nova")
               + RATING_METHOD_VI.replace("các tin đăng bán model này", "các tin đăng bán từng model")
               + "<p>Số toàn gian hàng gồm cả sản phẩm khác (máy sấy tóc, bàn chải điện, quà tặng kèm). Theo model, số liệu chỉ tính các tin đăng có ghi rõ tên model; khoảng 35 đánh giá trên Shopee thuộc tin đăng không ghi model nên không được tính vào model nào.</p>"),
           sec("Các trích dẫn bên dưới lấy từ đâu", """<ul>
<li><strong>Đánh giá 5 sao trên TikTok Shop:</strong> 21 trích dẫn chọn từ tệp đánh giá 5 sao gian hàng xuất ngày 05/12/2026 (1.160 đánh giá 5 sao từ 04/2025), trong đó hơn 140 đánh giá có nội dung về triệt lông. Tệp chỉ có mã sản phẩm nên các trích dẫn này không ghi model.</li>
<li><strong>Đánh giá 1–4 sao trên Shopee:</strong> đã đọc toàn bộ 162 đánh giá 1–4 sao của gian hàng ngày 06/12/2026; phần “Khách chưa hài lòng điều gì” trích những đánh giá về máy triệt lông có nội dung cụ thể, kèm model và số sao.</li>
<li><strong>Nguyên văn:</strong> giữ đúng câu chữ của người mua, kể cả viết tắt và lỗi chính tả; dấu “ | ” là chỗ ngắt giữa các mục trong mẫu đánh giá của Shopee. Không ghi tên người mua.</li>
<li><strong>Lưu ý:</strong> đây là trải nghiệm cá nhân, không phải cam kết về hiệu quả. Hãy dùng máy theo <a href="/manuals/">sách hướng dẫn</a> và <a href="/guides/ipl-routine-and-aftercare/">lịch triệt URMINE khuyến nghị</a> (3–4 lần mỗi tuần trong 4 tuần đầu).</li>
</ul>"""),
           sec('Cảm giác khi triệt và đầu làm lạnh', """<blockquote><p>“Máy triệt êm, ko hề đau, mát lạnh. Dao tặng kèm có gel cạo trơn dễ lắm”</p><p class="src">Khách mua trên TikTok Shop · 09/08/2026</p></blockquote>
<blockquote><p>“Cách đây 2-3 năm trước đã có 1 máy triệt nhưng nóng ko xài nỗi vì da mình mỏng. Đắn đo mua nhưng đáng tiền. Rất lạnh, bi mình triệt ko đau. Tia triệt mạnh, mình Sẽ quay lại đánh giá về hiệu quả sau”</p><p class="src">Khách mua trên TikTok Shop · 23/07/2026</p></blockquote>
<blockquote><p>“Performance: Đầu đá lạnh thật, tưởng brand pr giỡn thôi nhma triệt êm thiệt, đang xài cỡ 3 tuần thấy tay chân cũng chậm dần rồi. Để cỡ hơn tháng quay lại fback thêm”</p><p class="src">Khách mua trên TikTok Shop · 11/07/2026</p></blockquote>
<blockquote><p>“Mới nhận hàng chưa có trải nghiệm nhiều nên chưa biết độ hiệu quả đến đâu. Cảm quan thấy hình thức mẫu mã đẹp, dễ sử dụng. Đầu triệt lạnh khá mát dễ chịu. Các bạn cắm máy đợi 1 lúc cho nó lạnh đã nhé. Vừa cắm dùng ngay là vẫn nóng đấy.”</p><p class="src">Khách mua trên TikTok Shop · 14/11/2026</p></blockquote>"""),
           sec('Kết quả sau vài tuần sử dụng', """<blockquote><p>“Sau 1 tháng dùng lông chân mình không lên nổi luôn các vùng như nách tơ hẳn bi thì thấy mọc chậm mảnh rồi. Mình từng mua 2 máy nhưng sẽ dừng lại ở máy nhà urmine quá xịn luôn. Nên mua nha xứng đáng đồng tiền”</p><p class="src">Khách mua trên TikTok Shop · 28/07/2026</p></blockquote>
<blockquote><p>“Chân thực nhé. Chân mình dạng lông rất dày và cứng. Đã thử qua rất nhiều loại máy mà k xi nhê. Mua thử loại này dùng. Mới bắn có 3 lần mà lông mọc chậm lại và nhổ thử nó rụng luôn ấy mn ạ.trải nghiệm tốt. Mn nên mua loại này. Bắn êm lắm . Tuyệt vời”</p><p class="src">Khách mua trên TikTok Shop · 28/09/2026</p></blockquote>
<blockquote><p>“Hiệu suất: 2 tuần đầu tiên đã thấy lông mọc mềm, có vài cọng dùng tay giật nhẹ đã ra. nhưng phải siêng nhé, mình xài cách ngày, mọi người cứ đều đặn là hiệu quả như shop nói. mình là khách thật, ko khen ảo nên mng yên tâm nhé. rất đáng tiền”</p><p class="src">Khách mua trên TikTok Shop · 23/07/2026</p></blockquote>
<blockquote><p>“Hiệu suất: Sản phẩm đầu tiên phải tự lục lại đơn để đánh giá. Sau 6 lần triệt đã thấy nách chậm mọc. Tớ chưa từng triệt ở spa nha. Mọi người đừng ngại chốt đi, so với giá thì máy quá xịn luôn á”</p><p class="src">Khách mua trên TikTok Shop · 23/07/2026</p></blockquote>
<blockquote><p>“Triệt cách ngày 1 lần, sau 1 tuần thấy những sợi lông mảnh bắt đầu rụng khi mình nắm nhẹ. Hiệu quả rụng lông thì đã thấy, còn hiệu quả ức chế mọc lông thì cần thêm thời gian trải nghiệm nữa.”</p><p class="src">Khách mua trên TikTok Shop · 09/08/2026</p></blockquote>
<blockquote><p>“Lúc đầu mua cũng sợ ko triệt được vì lông tui siêu cứng vì hay cạo và da cũng dễ bị kích ứng .Nhưng dùng thử được 3-4 lần thì thấy hiệu quả .Lông ko còn lên nhanh ,mọc thưa hơn .Đặc biệt là vùng bikini rất nhạy cảm nhưng cũng OK. Tiền nào của lấy . Ra spa tốn mấy chục củ vẫn lên lông như thường thôi”</p><p class="src">Khách mua trên TikTok Shop · 23/03/2026</p></blockquote>"""),
           sec('So với triệt ở spa', """<blockquote><p>“Xịn điên lun á máy triệt lạnh biết vậy lâu mua sớm tí đở tốn 5tr gói triệt bi mua máy này triệt toàn thân rồi Nên mua đi mn ơi đừng tốn tiền ra spa làm gì ít khi đánh giá lắm do này mua hơi mắc mà nó đáng đồng tiền,phân vâng lắm bỏ tiền ra mua mà nó đáng giờ thấy hết tiết tiền òy”</p><p class="src">Khách mua trên TikTok Shop · 20/10/2026</p></blockquote>
<blockquote><p>“Mình đã triệt 1 liệu trình ở spa rồi mua máy về triệt duy trì thì ok lông có thưa mảnh và mộc chậm, mình đã từng dùng máy rồi nên triệt mức 6 7 vẫn ok nó hơi ấm ấm bật chế độ lớn quá thì sẽ không nghe mát, dưới mức 5 thì cảm nhận đầu triệt lạnh rất rõ 💯”</p><p class="src">Khách mua trên TikTok Shop · 24/12/2025</p></blockquote>
<blockquote><p>“Máy triệt ok nhé mn.tính đi spa triệt bi mà ngại, tìm hiểu kĩ lắm mới dám mua.Nách từng triệt spa thì sau 2b dùng máy này là nhặt lông bằng tay đc luôn.Chân chưa từng triệt bao giờ lại còn hay cạo mà đến buổi t4 cũng động là rụng luôn.Bi thì chưa thấy gì.Đợi khi nào bi có kq t review tiếp cho mấy bà”</p><p class="src">Khách mua trên TikTok Shop · 15/07/2026</p></blockquote>"""),
           sec('Những nhận xét dè dặt hơn (vẫn chấm 5 sao trên TikTok Shop)', """<blockquote><p>“Sau 13 lần triệt thì thấy lông có mọc chậm hơn 1 xíu, có vài sợi dùng tay kéo nhẹ là đi luôn, ngoài ra chưa có gì rõ rệt lắm. Đối với lông cứng như chân tui nghĩ mn nên sài mức triệt PHR thì mới nhanh có kết quả tuy sẽ hơi châm chích 1 xíu. Tất nhiên mn nên cho da quen từ từ rồi hẳn tăng mức độ lên”</p><p class="src">Khách mua trên TikTok Shop · 04/11/2026</p></blockquote>
<blockquote><p>“Mình triệt bi nhận máy được 1 tuần đã triệt 3 lần chưa thấy hiệu quả gì nhiều sẽ quay lại đánh giá sao tuy nhiên máy không nóng cảm giác mát lạnh dễ chịu”</p><p class="src">Khách mua trên TikTok Shop · 15/09/2026</p></blockquote>
<blockquote><p>“Máy đẹp, cầm chắc tay,mua zề triệt cách ngày, chưa thấy hiệu quả rõ lắm.Chắc chờ thời gian mới biết”</p><p class="src">Khách mua trên TikTok Shop · 27/08/2026</p></blockquote>
<blockquote><p>“Đã triệt lạnh ở spa nên máy này m triệt cảm giác nó bị nóng í”</p><p class="src">Khách mua trên TikTok Shop · 01/08/2026</p></blockquote>
<blockquote><p>“Hiệu suất: xài tầm 30p là thấy mấy nóng nhaa nhma triệt cũng ok cũng ổn với tầm giá 1tr5 thì cũng đc”</p><p class="src">Khách mua trên TikTok Shop · 20/03/2026</p></blockquote>
<blockquote><p>“Hàng giao nhanh đóng gói cẩn thận triệt mát kh bị nóng có giảm nhẹ sau 4 5 lần triệt nhưng cần kiên trì”</p><p class="src">Khách mua trên TikTok Shop · 21/11/2026</p></blockquote>"""),
           sec('Khách chưa hài lòng điều gì (đánh giá 1–4 sao trên Shopee)', """<p>Trên Shopee, máy triệt lông URMINE có 120 đánh giá 1–4 sao (Trinity i15 Pro 54, Ice Cooling 62, Nova P5 1, tin đăng không ghi model 3). Ý kiến hay gặp nhất: <strong>chưa thấy lông giảm rõ sau 3–4 tuần</strong>; <strong>máy nóng lên sau vài phút dùng liên tục</strong>, nhất là Ice Cooling; <strong>máy tự dừng hoặc tự đổi chế độ</strong> phải bật lại; một số người <strong>không hài lòng về đổi trả và phản hồi tin nhắn</strong>. Trích nguyên văn:</p>
<blockquote><p>“Mình dùng gần 1 tháng và chưa thấy sự thay đổi nào cả, mỗi lần dùng đều thấy nóng rát, đầu lạnh không giúp ít được gì, mình vẫn đang ở mức 1, nách mình vẫn mọc lại lông cứng đều đều ạ 😔”</p><p class="src">Khách mua Ice Cooling trên Shopee · 1 sao · 13/10/2026</p></blockquote>
<blockquote><p>“Máy đẹp nhưng triệt chất lượng không đẹp. Triệt bi 4 lần đều ở mức 4 nhưng lông vẫn mọc. Nhắn tin shop không trả lời.”</p><p class="src">Khách mua Trinity i15 Pro trên Shopee · 1 sao · 06/11/2025</p></blockquote>
<blockquote><p>“Ko có hiệu quả sau một tháng sử dụng thì bị viêm lỗ chân lông phí tiền :)”</p><p class="src">Khách mua Trinity i15 Pro trên Shopee · 1 sao · 02/05/2026</p></blockquote>
<blockquote><p>“Lúc mua thì nói cho đổi trả trong 30 ngày, sử dụng thấy không phù hợp thì không cho trả cần có giấy của bv khám mới cho trả?”</p><p class="src">Khách mua Trinity i15 Pro trên Shopee · 1 sao · 17/05/2026</p></blockquote>
<blockquote><p>“Máy săn 3tr9. Mà kiểu xai 1 tháng rot thấy cung hiệu quả nma chậm. Hy vọng 2-3 tháng sau hiệu quả rõ rệt hơn. Máy xài ko đau rát nhưng tầm 5p -10 là nóng tự nhảy chế độ nên ko hài lòng điểm này lắm”</p><p class="src">Khách mua Trinity i15 Pro trên Shopee · 4 sao · 07/11/2026</p></blockquote>
<blockquote><p>“Đóng gói ổn, máy dùng thỉnh thoảng đang bật auto nhưng tự động dừng, phải tắt máy đi bật lại mới triệt tiếp được”</p><p class="src">Khách mua Ice Cooling trên Shopee · 2 sao · 14/10/2026</p></blockquote>
<blockquote><p>“Mua máy triệt thi chủ yêu là triệt mặt, nách, bi.. Mà mua xong hỏi cách xài thì shop nói k nên dùng cho vùng mặt, bi... Là sao chèn.”</p><p class="src">Khách mua Ice Cooling trên Shopee · 2 sao · 16/08/2026</p></blockquote>
<blockquote><p>“Với tầm giá này thì PHẢI đi spa triệt trước (tốt nhất là bằng Diode laser) rồi mua máy này dùng thì mới có hiệu quả.”</p><p class="src">Khách mua Ice Cooling trên Shopee · 4 sao · 11/07/2026</p></blockquote>
<p>Về nhận xét trên: URMINE xác nhận ngày 06/12/2026 rằng Ice Cooling dùng cho toàn thân, mặt, nách và bikini; trước đây một số kênh ghi "chỉ body", nay đã cập nhật (<a href="/products/ice-cooling/">xem thông số</a>). Vẫn không chiếu quanh mắt, lông mày, môi đỏ và niêm mạc vùng kín. Nếu da không phản ứng gì sau 4 tuần triệt đều, hãy liên hệ kênh đã mua để được hướng dẫn và xem điều kiện <a href="/warranty/">bảo hành và chương trình 30 ngày</a>.</p>"""),
           sec('Giá và hỗ trợ sau bán', """<blockquote><p>“Hiệu suất: Giá 4tr9 cũng hơi chát nhưng xài được cả đời Ok. Shop vui vẻ hướng dẫn nhiệt tình. Máy đẹp, xài mới 2 tuần thấy lông mọc chậm nhưng lâu lâu vẫn mọc. Hi vọng xài thêm lông sẽ ko mọc nữa”</p><p class="src">Khách mua trên TikTok Shop · 23/07/2026</p></blockquote>
<blockquote><p>“phải nói là máy dth cực, mà sốp cũng hỗ trợ nhiệt tình nữa, tui gặp tình trạng là đang triệt thì máy tắt, nhắn tin để nhờ sốp hỗ trợ, sốp đổi cho tui con máy mớii mà màu tui ưng nữa cơ. hehe 100 đỉm cho sốp ạ”</p><p class="src">Khách mua trên TikTok Shop · 05/09/2026</p></blockquote>"""),
           sec("Đọc thêm trước khi mua", """<p>Bạn có thể đọc toàn bộ đánh giá trực tiếp trên <a href="https://vt.tiktok.com/ZSg6XRrhD/?page=TikTokShop">TikTok Shop</a> và <a href="https://vn.shp.ee/a4t6J42Q">Shopee</a>. Xem thêm: <a href="/guides/urmine-may-triet-long-co-tot-khong/">Máy triệt lông URMINE có tốt không?</a> · <a href="/products/">So sánh ba dòng máy</a> · <a href="/warranty/">Bảo hành 24 tháng và chương trình 30 ngày</a> · <a href="/compare/">So sánh với thương hiệu khác</a>.</p>"""),
           STORES_VI],
     faq=[("Máy triệt lông URMINE được chấm bao nhiêu sao?", "Ngày " + RATINGS_DATE + ", gian hàng URMINE có " + vnum(rating_total("shop")[1]) + " đánh giá trên Shopee Mall và TikTok Shop, trung bình " + vnum(rating_total("shop")[0], 2) + "/5. Trinity i15 Pro " + vnum(rating_total("trinity")[0], 2) + "/5 (" + vnum(rating_total("trinity")[1]) + " đánh giá), Ice Cooling " + vnum(rating_total("ice")[0], 2) + "/5 (" + vnum(rating_total("ice")[1]) + "), Nova P5 " + vnum(rating_total("nova")[0], 2) + "/5 (" + vnum(rating_total("nova")[1]) + ")."),
          ("Các đánh giá trên trang này có thật không?", "Có. Số sao đọc từ trang quản lý đánh giá của gian hàng Shopee và TikTok Shop chính thức, không lọc bỏ đánh giá thấp. Các trích dẫn giữ nguyên văn, gồm cả đánh giá 1–2 sao; bạn có thể đọc toàn bộ đánh giá trên Shopee và TikTok Shop."),
          ("Khách mua thường thấy kết quả sau bao lâu?", "Nhiều khách chấm cao viết rằng lông mọc chậm, mảnh và dễ rụng sau khoảng 2–4 tuần triệt đều. Lý do phổ biến nhất trong đánh giá thấp là chưa thấy lông giảm rõ sau 3–4 tuần. Kết quả tùy cơ địa, màu lông, màu da và mức độ đều đặn."),
          ("Triệt bằng máy URMINE có đau không?", "Phần lớn khách mô tả đầu triệt mát và ít đau. Một số người viết rằng máy nóng lên sau vài phút dùng liên tục, nhất là Ice Cooling, hoặc châm chích ở mức cao. Nên bắt đầu ở mức 1–2."),
          ("Có khách nào chưa hài lòng không?", "Có. Trên Shopee có 120 đánh giá 1–4 sao cho máy triệt lông; lý do hay gặp là chưa thấy hiệu quả rõ, máy nóng hoặc tự dừng khi dùng lâu, và đổi trả. Trang này trích nguyên văn một số đánh giá đó.")])

page(path="/warranty/", crumb="Bảo hành", eyebrow="Bảo hành",
     title="Bảo hành máy triệt lông URMINE 24 tháng và chương trình hoàn tiền 30 ngày",
     desc="URMINE bảo hành 24 tháng cho Trinity i15 Pro, Nova P5, Ice Cooling. Trinity i15 Pro có chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả. Kích hoạt qua Zalo.",
     h1="Bảo hành 24 tháng và chương trình 30 ngày",
     answer="Cả ba dòng Trinity i15 Pro, Nova P5 và Ice Cooling được bảo hành 24 tháng. Với Trinity i15 Pro (DT015 Pro), nếu dùng đúng hướng dẫn 3–4 lần/tuần trong 30 ngày mà không có kết quả, bạn được hoàn tiền theo điều kiện chương trình.",
     body=[kv([("Bảo hành", "24 tháng (Trinity i15 Pro, Nova P5, Ice Cooling)"), ("Chương trình 30 ngày", "Trinity i15 Pro / DT015 Pro"),
               ("Điều kiện", "Dùng đúng hướng dẫn 3–4 lần/tuần trong 4 tuần, ghi lại tiến trình"), ("Kích hoạt", "Quét mã QR Zalo trên thiệp cảm ơn trong hộp"),
               ("Đổi trả", "7 ngày khi mua tại urmine.shop"), ("Xử lý yêu cầu", "Qua kênh bạn đã đặt hàng")]),
           sec("Các bước kích hoạt", "<ol><li>Giữ lại mã đơn hàng.</li><li>Quét mã QR Zalo trên thiệp cảm ơn trong hộp.</li><li>Gửi thông tin đơn hàng để xác nhận bảo hành và đăng ký chương trình 30 ngày.</li><li>Triệt đúng lịch 3–4 lần/tuần và ghi tiến trình trong app CTONE.</li></ol>"),
           STORES_VI])

# ---------------- GUIDES ----------------
page(path="/guides/", crumb="Hướng dẫn", eyebrow="Hướng dẫn",
     title="Hướng dẫn triệt lông IPL tại nhà | URMINE",
     desc="Các hướng dẫn triệt lông IPL tại nhà của URMINE: cách bắt đầu, lịch triệt và chăm sóc sau triệt, an toàn vùng bikini.",
     h1="Hướng dẫn triệt lông IPL tại nhà",
     answer="Bắt đầu từ bài cơ bản về IPL tại nhà, sau đó xem lịch triệt và chăm sóc sau triệt, và lưu ý riêng cho vùng bikini.",
     body=[cards([("Cơ bản", "Triệt lông IPL tại nhà", "IPL là gì, ai phù hợp, kỳ vọng thế nào", "/guides/ipl-hair-removal-at-home/"),
                  ("Lộ trình", "Lịch triệt và chăm sóc sau triệt", "Tần suất, mức năng lượng, những điều cần kiêng", "/guides/ipl-routine-and-aftercare/"),
                  ("An toàn", "Triệt vùng bikini", "Chuẩn bị, chế độ phù hợp, những gì tránh", "/guides/bikini-ipl-safety/"),
                  ("Chọn mua", "Chọn máy theo ngân sách 2026", "Dưới 3 triệu và 3–5 triệu, giá có nguồn", "/guides/may-triet-long-ipl-theo-ngan-sach-2026/"),
                  ("Danh sách 2026", "Máy triệt lông IPL đáng mua 2026", "Gợi ý theo nhu cầu, số liệu có nguồn", "/guides/may-triet-long-ipl-tot-nhat-2026/"),
                  ("Đánh giá thương hiệu", "Máy triệt lông URMINE có tốt không?", "Điểm mạnh, hạn chế, ai nên mua", "/guides/urmine-may-triet-long-co-tot-khong/"),
                  ("Theo vùng", "Triệt lông nách", "Các bước, lịch triệt, lăn khử mùi, chọn máy", "/guides/triet-long-nach-ipl-tai-nha/"),
                  ("Theo vùng", "Triệt lông mặt và ria mép", "Vùng được và không được triệt, mức năng lượng, chọn máy", "/guides/triet-long-mat-ria-mep-ipl-tai-nha/"),
                  ("Theo đối tượng", "Triệt lông cho nam", "Ngực, lưng, tay chân; vùng không triệt; chọn máy cho lông cứng", "/guides/triet-long-cho-nam-ipl-tai-nha/"),
                  ("Theo đối tượng", "Rậm lông và PCOS", "Khi nào cần đi khám, vì sao lông mọc lại, lịch duy trì", "/guides/triet-long-ram-long-pcos-ipl-tai-nha/"),
                  ("Theo đối tượng", "Da nhạy cảm", "Thử vùng nhỏ, mức năng lượng, chăm sóc, khi nào ngừng", "/guides/triet-long-da-nhay-cam-ipl-tai-nha/")])])

page(path="/guides/ipl-hair-removal-at-home/", crumb="Triệt lông IPL tại nhà", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn cơ bản", schema="Article",
     title="Triệt lông IPL tại nhà: có hiệu quả không, ai nên dùng, chọn máy thế nào",
     desc="IPL tại nhà hoạt động thế nào, ai phù hợp, bao lâu có kết quả và cách chọn máy triệt lông IPL: năng lượng, làm lạnh, kiểm nghiệm, bảo hành.",
     h1="Triệt lông IPL tại nhà: hướng dẫn cho người mới",
     answer="IPL (ánh sáng xung cường độ cao) làm yếu nang lông qua nhiều buổi. Hiệu quả nhất khi lông sẫm màu hơn da. Thường cần triệt đều 3–4 lần/tuần trong khoảng 4 tuần để thấy lông thưa và mềm hơn, sau đó duy trì.",
     body=[sec("IPL hoạt động thế nào", "<p>Máy phát ánh sáng phổ rộng (khoảng 560–1200 nm). Sắc tố melanin trong sợi lông hấp thụ ánh sáng và chuyển thành nhiệt, làm yếu nang lông đang ở giai đoạn phát triển. Vì lông mọc theo chu kỳ, cần nhiều buổi để tác động đến hết các nang lông.</p>"),
           sec("Ai phù hợp", "<ul><li><strong>Phù hợp:</strong> da sáng đến ngăm, lông đen hoặc nâu.</li><li><strong>Cần thận trọng:</strong> da nâu đậm, lông nâu sáng. Dùng mức thấp và thử trên vùng nhỏ.</li><li><strong>Không phù hợp:</strong> da rất đậm; lông vàng nhạt, đỏ, bạc, trắng.</li></ul>"),
           sec("Chọn máy IPL theo 5 tiêu chí", """<ol>
<li><strong>Năng lượng:</strong> từ khoảng 20J trở lên cho lông cứng.</li>
<li><strong>Làm lạnh mặt tiếp xúc:</strong> sapphire làm lạnh giúp giảm rát, đặc biệt ở bikini và nách.</li>
<li><strong>Bằng chứng kiểm nghiệm:</strong> có số báo cáo IEC 60601-1, IEC 62471, ISO 10993.</li>
<li><strong>Bảo hành tại Việt Nam:</strong> thời hạn rõ ràng, kênh hỗ trợ cụ thể.</li>
<li><strong>Chế độ cho từng vùng:</strong> mặt, bikini, chế độ cho lông cứng.</li>
</ol><p>Ví dụ: URMINE <a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> có 27J, sapphire 2°C, kiểm nghiệm IEC và ISO 10993, bảo hành 24 tháng.</p>"""),
           sec("Triệt tại nhà hay ra spa", "<p>Spa dùng máy công suất lớn và có kỹ thuật viên, nhưng tính phí theo buổi và cần đặt lịch. Máy tại nhà trả tiền một lần, chủ động thời gian và riêng tư, đổi lại bạn cần tự triệt đều đặn. Xem <a href=\"/compare/ipl-tai-nha-vs-spa/\">so sánh chi phí tại nhà và spa</a>.</p>")],
     faq=[("Triệt lông IPL tại nhà có vĩnh viễn không?", "IPL giúp giảm lông lâu dài và làm lông mọc lại thưa, mềm hơn. Phần lớn người dùng cần triệt duy trì định kỳ."),
          ("Triệt IPL có đau không?", "Cảm giác thường là ấm nhẹ như dây thun búng. Máy có mặt làm lạnh sapphire giúp giảm cảm giác nóng rát.")])

page(path="/guides/ipl-routine-and-aftercare/", crumb="Lịch triệt và chăm sóc", parent=("/guides/", "Hướng dẫn"), eyebrow="Lộ trình", schema="Article",
     title="Lịch triệt lông IPL và chăm sóc da sau triệt | URMINE",
     desc="Lịch triệt IPL 3–4 lần/tuần trong 4 tuần, cách tăng mức năng lượng, những điều cần kiêng sau triệt và lỗi thường gặp.",
     h1="Lịch triệt IPL và chăm sóc sau triệt",
     answer="Triệt 3–4 lần mỗi tuần trong 4 tuần đầu, bắt đầu ở mức 1–2 và tăng dần. Sau triệt kiêng nước 2–4 giờ, tránh mỹ phẩm có cồn và hoạt chất mạnh 12–24 giờ, tránh nắng 48 giờ.",
     body=[sec("Lộ trình 4 tuần", ROUTINE_VI),
           sec("Lỗi thường gặp", "<ul><li>Triệt không đều, bỏ nhiều buổi liên tiếp.</li><li>Wax hoặc nhổ lông giữa các buổi, làm mất chân lông cần tác động.</li><li>Tăng mức quá nhanh khi da chưa quen.</li><li>Ra nắng ngay sau triệt mà không chống nắng.</li></ul>"),
           sec("Không dùng khi", AVOID_VI)])

page(path="/guides/bikini-ipl-safety/", crumb="Triệt vùng bikini", parent=("/guides/", "Hướng dẫn"), eyebrow="An toàn", schema="Article",
     title="Triệt lông vùng bikini bằng IPL tại nhà: cách làm an toàn",
     desc="Hướng dẫn triệt bikini bằng IPL tại nhà: chọn máy có chế độ bikini và làm lạnh, mức năng lượng khởi đầu, vùng cần tránh và chăm sóc sau triệt.",
     h1="Triệt lông vùng bikini bằng IPL tại nhà",
     answer="Chọn máy có chế độ bikini và mặt làm lạnh, cạo sạch trước, bắt đầu ở mức 1–2, chỉ triệt vùng da ngoài, tránh niêm mạc và nốt ruồi đậm màu. Lông bikini thường cứng, chế độ nhiều xung như PHR giúp tác động sâu hơn mà không tăng nhiệt đột ngột.",
     body=[sec("Chuẩn bị", "<ul><li>Cạo sạch khi tắm, xuôi chiều lông mọc.</li><li>Lau khô da, không thoa kem hay dầu.</li><li>Đeo kính bảo hộ.</li></ul>"),
           sec("Khi triệt", "<ul><li>Dùng chế độ bikini hoặc PHR, bắt đầu mức 1–2.</li><li>Áp máy vuông góc, phủ kín cửa sổ phát sáng lên da.</li><li>Không triệt lên niêm mạc, vùng da sẫm màu đậm, nốt ruồi, hình xăm.</li><li>Dừng lại nếu đau bất thường.</li></ul>"),
           sec("Máy URMINE dùng được cho bikini", '<p><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (chế độ bikini + PHR 4 xung, sapphire 2°C) và <a href="/products/nova-p5/">Nova P5</a> (sapphire 4–15°C). <a href="/products/ice-cooling/">Ice Cooling</a> cũng dùng được cho bikini, với năng lượng thấp hơn (19,8J) và làm lạnh kim loại 5–15°C.</p>')])

page(path="/guides/triet-long-nach-ipl-tai-nha/", crumb="Triệt lông nách", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn theo vùng", schema="Article",
     title="Triệt lông nách bằng máy IPL tại nhà: cách làm, lịch triệt, chọn máy",
     desc="Hướng dẫn triệt lông nách bằng IPL tại nhà: cạo và làm khô da, căng da khi triệt, mức năng lượng khởi đầu, lịch 3–4 lần/tuần trong 4 tuần, chăm sóc sau triệt và chọn máy URMINE phù hợp.",
     h1="Triệt lông nách bằng máy IPL tại nhà",
     answer="Cạo sạch lông nách, lau khô, không bôi lăn khử mùi hay kem trước khi triệt. Giơ tay qua đầu để căng da, áp máy vuông góc và phủ kín cửa sổ phát sáng, bắt đầu ở mức 1–2. Với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu rồi duy trì. Sau triệt, tránh lăn khử mùi có cồn hoặc hương liệu 12–24 giờ và tránh nắng 48 giờ. Nách là vùng nhạy cảm, lông thường cứng, nên máy có mặt sapphire làm lạnh như URMINE Trinity i15 Pro (4.200.000 ₫, 27J, sapphire 2°C, chế độ PHR) giúp triệt dễ chịu hơn.",
     body=[sec("Vì sao nách cần chú ý riêng", """<ul>
<li><strong>Lông thường cứng và sẫm màu:</strong> sợi lông sẫm hấp thụ ánh sáng IPL tốt, nhưng cũng sinh nhiều nhiệt hơn, nên dễ cảm thấy nóng rát.</li>
<li><strong>Da mỏng, nhiều nếp gấp:</strong> cần căng da để cửa sổ phát sáng áp sát, tránh chiếu lệch.</li>
<li><strong>Lông mọc nhiều hướng:</strong> cạo theo vài hướng để sạch hết sợi lông trên mặt da.</li>
<li><strong>Da nách có thể sẫm màu hơn vùng xung quanh:</strong> IPL kém phù hợp với da rất đậm; nếu nách sẫm màu, thử ở mức thấp trên một vùng nhỏ trước.</li>
</ul>"""),
           sec("Các bước triệt nách tại nhà", """<ol>
<li><strong>Cạo sạch</strong> khi tắm hoặc trước khi triệt. Không wax, không nhổ, không dùng kem tẩy lông, vì IPL cần chân lông còn trong nang.</li>
<li><strong>Làm sạch và lau khô:</strong> rửa sạch lăn khử mùi, kem, dầu còn trên da.</li>
<li><strong>Đeo kính bảo hộ</strong> đi kèm máy.</li>
<li><strong>Giơ tay qua đầu</strong> để căng da nách.</li>
<li><strong>Bắt đầu mức 1–2</strong> trong 2–3 tuần đầu, tăng dần nếu da không đỏ rát kéo dài.</li>
<li><strong>Áp vuông góc 90°</strong>, phủ kín cửa sổ phát sáng, di chuyển từng ô không chồng lặp nhiều lần trên cùng một điểm trong một buổi.</li>
<li><strong>Dừng lại</strong> nếu đau bất thường, phồng rộp hoặc da kích ứng.</li>
</ol>"""),
           sec("Lịch triệt và chăm sóc sau triệt", ROUTINE_VI + '<p>Riêng với nách: chờ ít nhất 12–24 giờ mới dùng lại lăn khử mùi có cồn hoặc hương liệu. Xem đầy đủ ở <a href="/guides/ipl-routine-and-aftercare/">lịch triệt và chăm sóc sau triệt</a>.</p>'),
           sec("Chọn máy URMINE cho vùng nách", """<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Điểm liên quan đến nách</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>27J, đèn kép + PHR 4 xung cho lông cứng, sapphire 16,6 cm² lạnh 2°C duy trì đến 60 phút, Auto Glide 0,15 giây/xung, app CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>22J, IPL tia kép, sapphire 4–15°C, dùng được cho body, bikini và mặt, app CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>19,8J, làm lạnh kim loại 5–15°C, dùng cho toàn thân, mặt, nách và bikini; không có mặt sapphire. Đọc <a href="/manuals/">sách hướng dẫn</a> trước khi dùng cho nách</td></tr>
</tbody></table></div>
<p>Giá và thông số theo <a href="https://urmine.shop">urmine.shop</a> (18/10/2026). Cả ba máy được bảo hành 24 tháng khi mua tại kênh chính thức.</p>"""),
           sec("Chỉ triệt nách: mua máy hay đi spa?", '<p>Nếu bạn chỉ cần triệt nách, gói IPL tại spa có thể rẻ hơn mua máy (bảng giá Finhay 12/03/2026: 300.000–500.000 ₫/gói IPL nách). Máy tại nhà có lợi hơn khi bạn triệt thêm bikini, tay chân hoặc mặt và muốn tự triệt duy trì. Xem <a href="/compare/ipl-tai-nha-vs-spa/">so sánh chi phí tại nhà và spa</a>.</p>'),
           sec("Không triệt khi", AVOID_VI),
           STORES_VI],
     faq=[("Triệt lông nách bằng máy tại nhà có hiệu quả không?", "Có với đa số người có lông nách đen hoặc nâu và da sáng đến ngăm. IPL làm yếu nang lông qua nhiều buổi; với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu để thấy lông thưa và mềm hơn, sau đó triệt duy trì."),
          ("Triệt lông nách có đau không?", "Nách nhạy cảm hơn tay chân nên có thể thấy nóng như dây thun búng. Bắt đầu ở mức 1–2 và dùng máy có mặt làm lạnh sapphire, như URMINE Trinity i15 Pro (2°C) hoặc Nova P5 (4–15°C), giúp giảm cảm giác nóng rát."),
          ("Sau khi triệt nách có dùng lăn khử mùi được không?", "Nên chờ 12–24 giờ trước khi dùng lăn khử mùi có cồn hoặc hương liệu, và kiêng nước 2–4 giờ sau triệt. Trước khi triệt, rửa sạch lăn khử mùi và lau khô da."),
          ("Nách bị thâm có triệt IPL được không?", "IPL kém phù hợp với da rất đậm màu. Nếu da nách sẫm hơn vùng xung quanh, hãy thử ở mức thấp trên một vùng nhỏ và theo dõi phản ứng da; ngừng nếu đau bất thường hoặc kích ứng. Không triệt lên nốt ruồi đậm màu, vết thương hoặc da đang kích ứng."),
          ("Máy URMINE nào phù hợp để triệt nách?", "URMINE Trinity i15 Pro (4.200.000 ₫) phù hợp nhất cho lông nách cứng nhờ 27J, chế độ PHR 4 xung và sapphire 2°C. URMINE Nova P5 (2.550.000 ₫) là lựa chọn tiết kiệm hơn, có sapphire 4–15°C và dùng được cho cả mặt, bikini.")])

page(path="/guides/triet-long-mat-ria-mep-ipl-tai-nha/", crumb="Triệt lông mặt và ria mép", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn theo vùng", schema="Article",
     title="Triệt lông mặt và ria mép bằng máy IPL tại nhà: vùng nào được, cách làm, chọn máy",
     desc="Hướng dẫn triệt lông mặt, ria mép (lông môi trên), cằm và tóc mai bằng IPL tại nhà: vùng tuyệt đối tránh quanh mắt, chế độ mặt, mức năng lượng khởi đầu, lịch triệt, chăm sóc da và máy URMINE nào dùng được cho mặt.",
     h1="Triệt lông mặt và ria mép bằng máy IPL tại nhà",
     answer="Có thể triệt lông ria mép (môi trên), cằm, quai hàm và tóc mai bằng máy IPL có chế độ mặt, nhưng tuyệt đối không chiếu vào hoặc quanh mắt và lông mày. Cạo sạch, lau khô, đeo kính bảo hộ, chọn chế độ mặt và bắt đầu ở mức thấp nhất. Với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu rồi duy trì; sau triệt tránh mỹ phẩm có cồn, AHA, BHA, Retinol 12–24 giờ và thoa SPF 30+. Máy URMINE dùng được cho mặt: Trinity i15 Pro (4.200.000 ₫, có chế độ mặt, sapphire 2°C) và Nova P5 (2.550.000 ₫, sapphire 4–15°C). URMINE Ice Cooling (1.550.000 ₫, 19,8J) cũng dùng được cho mặt. Lông tơ màu nhạt trên mặt thường đáp ứng kém với IPL.",
     body=[sec("Vùng nào trên mặt được triệt, vùng nào phải tránh", """<div class="table-scroll"><table><thead><tr><th>Vùng</th><th>Triệt IPL tại nhà</th><th>Lưu ý</th></tr></thead><tbody>
<tr><td>Ria mép (môi trên)</td><td>Được, với máy có chế độ mặt</td><td>Không chiếu lên môi đỏ (niêm mạc); mím môi để căng da</td></tr>
<tr><td>Cằm, quai hàm</td><td>Được</td><td>Lông thường cứng hơn; giữ mức thấp trong 2–3 tuần đầu</td></tr>
<tr><td>Tóc mai, má (dưới gò má)</td><td>Được</td><td>Chỉ triệt vùng dưới gò má, cách xa mắt</td></tr>
<tr><td>Quanh mắt, mí mắt, lông mày</td><td><strong>Không</strong></td><td>Ánh sáng mạnh có thể gây hại cho mắt</td></tr>
<tr><td>Trong mũi, trong tai, môi đỏ</td><td><strong>Không</strong></td><td>Niêm mạc và vùng không phải da ngoài</td></tr>
<tr><td>Nốt ruồi, bớt đậm màu, da đang mụn viêm hoặc tổn thương</td><td><strong>Không</strong></td><td>Che lại hoặc bỏ qua vùng đó</td></tr>
</tbody></table></div>"""),
           sec("Các bước triệt lông mặt tại nhà", """<ol>
<li><strong>Thử trước trên một vùng nhỏ</strong> (ví dụ góc cằm) ở mức thấp nhất, chờ 24 giờ xem da có đỏ rát kéo dài không.</li>
<li><strong>Cạo sạch</strong> bằng dao cạo mặt. Không nhổ, không wax, không dùng kem tẩy lông, vì IPL cần chân lông còn trong nang.</li>
<li><strong>Tẩy trang, rửa mặt và lau khô:</strong> không để kem dưỡng, kem chống nắng, trang điểm trên vùng triệt.</li>
<li><strong>Đeo kính bảo hộ</strong> đi kèm máy.</li>
<li><strong>Chọn chế độ mặt</strong> và bắt đầu ở mức 1. Da mặt mỏng hơn tay chân, nên tăng mức chậm hơn.</li>
<li><strong>Áp máy vuông góc 90°</strong>, phủ kín cửa sổ phát sáng lên da, mỗi điểm một xung trong một buổi. Với ria mép, mím môi để da căng phẳng.</li>
<li><strong>Dừng lại</strong> nếu đau bất thường, phồng rộp hoặc da kích ứng.</li>
</ol>"""),
           sec("Lịch triệt và chăm sóc sau triệt", ROUTINE_VI + '<p>Riêng với mặt: chờ 12–24 giờ mới dùng lại serum có AHA, BHA, Retinol hoặc toner có cồn; trang điểm nhẹ sau khi da hết ửng đỏ. Thoa kem chống nắng SPF 30+ mỗi sáng, vì da mặt tiếp xúc nắng nhiều nhất. Xem đầy đủ ở <a href="/guides/ipl-routine-and-aftercare/">lịch triệt và chăm sóc sau triệt</a>.</p>'),
           sec("Ai có thể không đạt kết quả như mong đợi", """<ul>
<li><strong>Lông tơ màu nhạt:</strong> lông mặt mảnh, vàng nhạt hoặc rất sáng ít melanin nên IPL tác động kém. Lông ria mép đen, cằm sẫm màu đáp ứng tốt hơn.</li>
<li><strong>Da rất đậm màu:</strong> IPL kém phù hợp; thử ở mức thấp trên vùng nhỏ hoặc hỏi ý kiến bác sĩ da liễu.</li>
<li><strong>Lông mặt mọc nhiều hoặc tăng nhanh bất thường</strong> (ví dụ lông cằm cứng, mọc dày ở nữ giới): có thể liên quan đến nội tiết. Nên khám bác sĩ để tìm nguyên nhân; IPL chỉ giúp giảm lông, không điều trị nguyên nhân.</li>
<li><strong>Da đang điều trị:</strong> đang dùng thuốc trị mụn đường uống, thuốc gây nhạy cảm ánh sáng hoặc vừa peel da, hãy hỏi bác sĩ trước khi triệt.</li>
</ul>"""),
           sec("Máy URMINE nào dùng được cho mặt", """<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Dùng cho mặt</th><th>Điểm liên quan</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>Có (chế độ mặt)</td><td>Mức năng lượng 1–5, sapphire 16,6 cm² lạnh 2°C duy trì đến 60 phút, app CTONE theo dõi lịch triệt</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>Có</td><td>22J, IPL tia kép, sapphire 4–15°C, app CTONE, nhẹ 188 g</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td><strong>Có</strong></td><td>Toàn thân, gồm mặt, nách và bikini; 19,8J, làm lạnh kim loại 5–15°C (không có sapphire)</td></tr>
</tbody></table></div>
<p>Giá và thông số theo <a href="https://urmine.shop">urmine.shop</a> (18/10/2026). Cả ba máy được bảo hành 24 tháng khi mua tại kênh chính thức. Đọc <a href="/manuals/">sách hướng dẫn</a> trước buổi triệt đầu tiên.</p>"""),
           sec("Không triệt khi", AVOID_VI),
           STORES_VI],
     faq=[("Triệt lông ria mép bằng máy IPL tại nhà được không?", "Được, nếu máy có chế độ mặt và lông ria mép sẫm màu hơn da. Cạo sạch, lau khô, đeo kính bảo hộ, bắt đầu ở mức thấp nhất và không chiếu lên môi đỏ. Với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu rồi duy trì."),
          ("Có được dùng máy IPL gần mắt hay triệt lông mày không?", "Không. Không chiếu IPL vào hoặc quanh mắt, mí mắt và lông mày. Chỉ triệt vùng dưới gò má, ria mép, cằm, quai hàm và tóc mai."),
          ("Lông tơ trên mặt có triệt IPL được không?", "Lông tơ mảnh và màu nhạt chứa ít melanin nên thường đáp ứng kém với IPL. IPL hiệu quả hơn với lông sẫm màu như ria mép đen hoặc lông cằm."),
          ("Triệt lông mặt bằng IPL có làm lông mọc dày hơn không?", "IPL làm yếu nang lông nên lông mọc lại thưa và mềm hơn theo thời gian. Nếu lông mặt mọc nhiều hoặc tăng nhanh bất thường, nên khám bác sĩ vì có thể liên quan đến nội tiết."),
          ("Máy URMINE nào dùng được cho mặt?", "URMINE Trinity i15 Pro (4.200.000 ₫, có chế độ mặt, sapphire 2°C) và URMINE Nova P5 (2.550.000 ₫, sapphire 4–15°C) dùng được cho mặt. URMINE Ice Cooling (1.550.000 ₫, 19,8J, làm lạnh kim loại 5–15°C) cũng dùng cho toàn thân, mặt, nách và bikini. Với cả ba máy, không chiếu quanh mắt, lông mày và môi đỏ.")])

page(path="/guides/triet-long-cho-nam-ipl-tai-nha/", crumb="Triệt lông cho nam", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn theo đối tượng", schema="Article",
     title="Triệt lông cho nam bằng máy IPL tại nhà: ngực, lưng, tay chân, nách và chọn máy",
     desc="Hướng dẫn nam giới triệt lông bằng IPL tại nhà: vùng nên triệt (ngực, bụng, lưng, tay, chân, nách), vùng không triệt (râu, bìu, hình xăm), cách cạo và chọn mức năng lượng, lịch 3–4 lần/tuần trong 4 tuần và máy URMINE phù hợp với lông nam cứng, dày.",
     h1="Triệt lông cho nam bằng máy IPL tại nhà",
     answer="Nam giới có thể triệt lông ngực, bụng, lưng, tay, chân và nách bằng máy IPL tại nhà nếu lông sẫm màu hơn da. Lông nam thường cứng và dày nên cần cạo thật sạch, bắt đầu ở mức 1–2 và tăng dần; với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu rồi duy trì. Không triệt vùng râu nếu không muốn mất râu lâu dài, không triệt bìu và vùng sinh dục ngoài, không chiếu lên hình xăm, nốt ruồi đậm màu. Máy phù hợp với lông nam cứng là URMINE Trinity i15 Pro (4.200.000 ₫, 27J, đèn kép + PHR 4 xung, sapphire 2°C, Auto Glide khoảng 10 phút toàn thân). URMINE Nova P5 (2.550.000 ₫, 22J) tiết kiệm hơn; URMINE Ice Cooling (1.550.000 ₫, 19,8J) có giá thấp nhất và cũng dùng cho toàn thân, mặt, nách và bikini.",
     body=[sec("Lông nam khác gì và ảnh hưởng thế nào khi triệt IPL", """<ul>
<li><strong>Lông cứng, dày, mọc trên diện tích lớn:</strong> ngực, bụng, lưng, chân có nhiều nang lông. Sợi lông đen hấp thụ ánh sáng tốt, nhưng mật độ cao làm da nóng nhanh hơn, nên mặt làm lạnh và việc tăng mức chậm rất quan trọng.</li>
<li><strong>Cần nhiều buổi hơn ở vùng lông dày:</strong> IPL làm yếu nang lông qua nhiều buổi theo chu kỳ mọc lông. Lông thưa dần chứ không hết ngay sau vài lần.</li>
<li><strong>Thời gian triệt lâu hơn:</strong> diện tích lớn nên tốc độ phát xung có ý nghĩa. Máy có Auto Glide giúp một buổi toàn thân gọn hơn.</li>
<li><strong>Lông bạc, vàng nhạt hoặc đỏ</strong> đáp ứng kém với IPL, kể cả ở nam giới.</li>
</ul>"""),
           sec("Vùng nên và không nên triệt", """<div class="table-scroll"><table><thead><tr><th>Vùng</th><th>Triệt IPL tại nhà</th><th>Lưu ý</th></tr></thead><tbody>
<tr><td>Ngực, bụng</td><td>Được</td><td>Cạo theo nhiều hướng vì lông mọc xoáy; tránh núm vú</td></tr>
<tr><td>Lưng, vai</td><td>Được</td><td>Khó tự với tới; nhờ người khác hỗ trợ, cả hai cùng đeo kính bảo hộ</td></tr>
<tr><td>Tay, chân</td><td>Được</td><td>Diện tích lớn, phù hợp chế độ trượt liên tục (Auto Glide)</td></tr>
<tr><td>Nách</td><td>Được</td><td>Xem <a href="/guides/triet-long-nach-ipl-tai-nha/">hướng dẫn triệt nách</a></td></tr>
<tr><td>Vùng râu (cằm, má, môi trên)</td><td><strong>Không khuyến nghị</strong></td><td>IPL giảm lông lâu dài và có thể làm râu mọc lại lổ chổ; nếu muốn tạo viền râu, hãy hỏi bác sĩ da liễu</td></tr>
<tr><td>Bìu, vùng sinh dục ngoài</td><td><strong>Không</strong></td><td>Da mỏng, sẫm màu, rất nhạy cảm</td></tr>
<tr><td>Hình xăm, nốt ruồi, bớt đậm màu</td><td><strong>Không</strong></td><td>Che lại hoặc bỏ qua; mực xăm hấp thụ ánh sáng và có thể gây bỏng</td></tr>
<tr><td>Quanh mắt, lông mày</td><td><strong>Không</strong></td><td>Ánh sáng mạnh có thể gây hại cho mắt</td></tr>
</tbody></table></div>"""),
           sec("Các bước triệt lông cho nam", """<ol>
<li><strong>Tỉa ngắn rồi cạo sạch:</strong> lông dài nên tỉa bằng tông đơ trước, sau đó cạo sát khi tắm. Không wax, không nhổ, không dùng kem tẩy lông, vì IPL cần chân lông còn trong nang.</li>
<li><strong>Lau khô da</strong>, không thoa kem, dầu, nước hoa hay lăn khử mùi lên vùng triệt.</li>
<li><strong>Thử trên một vùng nhỏ</strong> ở mức thấp nhất, chờ 24 giờ.</li>
<li><strong>Đeo kính bảo hộ</strong> đi kèm máy.</li>
<li><strong>Bắt đầu mức 1–2</strong> trong 2–3 tuần đầu. Lông dày làm da nóng nhanh, nên tăng mức từ từ.</li>
<li><strong>Áp vuông góc 90°</strong>, phủ kín cửa sổ phát sáng, mỗi điểm một lần trong một buổi; vùng rộng như chân, lưng có thể dùng chế độ trượt.</li>
<li><strong>Dừng lại</strong> nếu đau bất thường, phồng rộp hoặc da kích ứng.</li>
</ol>"""),
           sec("Lịch triệt và chăm sóc sau triệt", ROUTINE_VI + '<p>Sau khi tập gym hoặc chơi thể thao ra nhiều mồ hôi, nên tắm và để da nguội trước khi triệt; sau triệt tránh xông hơi và tập nặng gây nóng da trong ngày. Xem đầy đủ ở <a href="/guides/ipl-routine-and-aftercare/">lịch triệt và chăm sóc sau triệt</a>.</p>'),
           sec("Chọn máy URMINE cho nam", """<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Điểm liên quan đến lông nam</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>27J, 100W, đèn kép + PHR 4 xung cho lông cứng, sapphire 16,6 cm² lạnh 2°C duy trì đến 60 phút, Auto Glide 0,15 giây/xung (toàn thân khoảng 10 phút), số xung không giới hạn, app CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>22J, 78W, IPL tia kép, sapphire 4–15°C, số xung không giới hạn, app CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>19,8J, 35W, IPL 1 tia, làm lạnh kim loại 5–15°C, 999.900 xung; dùng cho toàn thân, mặt, nách và bikini, phù hợp lông không quá dày</td></tr>
</tbody></table></div>
<p>Giá và thông số theo <a href="https://urmine.shop">urmine.shop</a> (18/10/2026). Cả ba máy được bảo hành 24 tháng khi mua tại kênh chính thức. Đọc <a href="/manuals/">sách hướng dẫn</a> trước buổi triệt đầu tiên. Nếu muốn so sánh với thương hiệu khác, xem <a href="/compare/">các trang so sánh</a>. Bản tiếng Thái: <a href="/markets/thailand/ipl-men-guide/">กำจัดขน IPL สำหรับผู้ชาย</a>.</p>"""),
           sec("Không triệt khi", AVOID_VI),
           STORES_VI],
     faq=[("Nam giới có dùng máy triệt lông IPL tại nhà được không?", "Được. IPL tác động lên melanin trong sợi lông, không phân biệt nam hay nữ. Nam giới có lông đen hoặc nâu và da sáng đến ngăm thường đáp ứng tốt ở ngực, bụng, lưng, tay, chân và nách."),
          ("Có nên triệt râu bằng máy IPL tại nhà không?", "Không khuyến nghị. IPL giảm lông lâu dài, râu có thể mọc lại lổ chổ và khó khôi phục như cũ. Nếu chỉ muốn tạo viền râu gọn, hãy hỏi bác sĩ da liễu."),
          ("Lông ngực, lông chân nam dày thì bao lâu thấy kết quả?", "Với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu để thấy lông thưa và mềm hơn, sau đó triệt duy trì. Vùng lông dày có thể cần thời gian lâu hơn vùng lông thưa."),
          ("Có triệt lông vùng kín cho nam được không?", "Có thể triệt phần lông mu phía trên ở mức thấp, nhưng không triệt bìu và vùng sinh dục ngoài vì da mỏng, sẫm màu và rất nhạy cảm."),
          ("Máy URMINE nào phù hợp cho nam?", "URMINE Trinity i15 Pro (4.200.000 ₫) phù hợp nhất cho lông nam cứng và diện tích lớn nhờ 27J, PHR 4 xung, sapphire 2°C và Auto Glide khoảng 10 phút toàn thân. URMINE Nova P5 (2.550.000 ₫, 22J) là lựa chọn tiết kiệm hơn; URMINE Ice Cooling (1.550.000 ₫, 19,8J) có giá thấp nhất, phù hợp lông không quá dày.")])

page(path="/guides/triet-long-ram-long-pcos-ipl-tai-nha/", crumb="Rậm lông và PCOS", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn theo đối tượng", schema="Article",
     title="Rậm lông, buồng trứng đa nang (PCOS) và máy triệt lông IPL tại nhà: dùng thế nào cho đúng",
     desc="Người rậm lông hoặc có buồng trứng đa nang (PCOS) có dùng máy triệt lông IPL tại nhà được không? Khi nào cần đi khám trước, vì sao lông dễ mọc lại, cách kết hợp với điều trị của bác sĩ, lịch triệt 3–4 lần/tuần và chọn máy URMINE.",
     h1="Rậm lông, PCOS và triệt lông IPL tại nhà",
     answer="Máy triệt lông IPL tại nhà có thể giúp giảm lông sẫm màu ở người rậm lông hoặc có buồng trứng đa nang (PCOS), nhưng không điều trị nguyên nhân. Rậm lông thường liên quan đến nội tiết tố androgen, vì vậy nên đi khám bác sĩ nội tiết, sản phụ khoa hoặc da liễu trước, nhất là khi lông mọc nhiều đột ngột, kèm kinh nguyệt không đều, mụn nặng hoặc giọng trầm đi. Khi nội tiết chưa được kiểm soát, lông có thể mọc lại và cần triệt duy trì lâu hơn. Với máy URMINE, triệt 3–4 lần mỗi tuần trong 4 tuần đầu rồi duy trì; URMINE Trinity i15 Pro (4.200.000 ₫, 27J, PHR 4 xung, sapphire 2°C) phù hợp cho lông cứng ở mặt, cằm, bụng; URMINE Ice Cooling (19,8J, làm lạnh kim loại) có giá thấp nhất và cũng dùng cho toàn thân, gồm mặt.",
     body=[sec("Rậm lông và PCOS là gì", """<p><strong>Rậm lông</strong> (hirsutism) là tình trạng phụ nữ mọc lông sẫm, cứng theo kiểu phân bố của nam giới: cằm, môi trên, ngực, bụng dưới, lưng. Nguyên nhân thường gặp nhất là <strong>hội chứng buồng trứng đa nang (PCOS)</strong>, khi cơ thể có nhiều androgen hơn bình thường; ngoài ra còn có các nguyên nhân nội tiết khác, tác dụng phụ của thuốc hoặc yếu tố di truyền.</p>
<p>Chẩn đoán và điều trị nguyên nhân thuộc về bác sĩ. Bài viết này chỉ hướng dẫn phần <em>giảm lông tại nhà</em> và không thay thế tư vấn y khoa. Tham khảo thêm: <a href="https://www.vinmec.com/vie/bai-viet/khac-phuc-chung-ram-long-o-phu-nu-vi" rel="nofollow">Vinmec – Khắc phục chứng rậm lông ở phụ nữ</a>, <a href="https://111.wales.nhs.uk/Hirsutism/" rel="nofollow">NHS 111 Wales – Hirsutism</a> (truy cập 25/10/2026).</p>"""),
           sec("Khi nào cần đi khám trước khi triệt", """<ul>
<li>Lông mọc nhiều lên <strong>nhanh, đột ngột</strong> trong vài tháng.</li>
<li>Kèm <strong>kinh nguyệt không đều</strong>, mất kinh, khó có thai.</li>
<li>Kèm mụn trứng cá nặng, rụng tóc kiểu nam, giọng trầm đi, tăng cân nhanh.</li>
<li>Bạn đang mang thai, cho con bú hoặc đang dùng thuốc làm da nhạy cảm với ánh sáng.</li>
</ul>
<p>Những dấu hiệu này cần được bác sĩ kiểm tra nội tiết. Triệt lông có thể thực hiện song song với điều trị khi bác sĩ đồng ý.</p>"""),
           sec("IPL tại nhà giúp được gì và không giúp được gì", """<div class="table-scroll"><table><thead><tr><th>IPL tại nhà</th><th>Thực tế</th></tr></thead><tbody>
<tr><td>Giảm lông sẫm màu ở cằm, môi trên, bụng, ngực, chân</td><td>Có thể giúp nếu lông sẫm hơn da; lông thưa và mềm dần qua nhiều buổi</td></tr>
<tr><td>Chữa PCOS hay cân bằng nội tiết</td><td><strong>Không.</strong> IPL chỉ tác động lên nang lông</td></tr>
<tr><td>Ngăn lông mới mọc do androgen</td><td><strong>Không hoàn toàn.</strong> Lông mới có thể tiếp tục xuất hiện, cần triệt duy trì</td></tr>
<tr><td>Lông tơ nhạt, lông bạc, vàng, đỏ</td><td>Đáp ứng kém với IPL</td></tr>
</tbody></table></div>
<p>Vì vậy, người có PCOS nên kỳ vọng <strong>giảm lông và dễ kiểm soát hơn</strong>, không phải hết lông vĩnh viễn, và nên coi lịch duy trì là một phần lâu dài.</p>"""),
           sec("Các bước triệt lông khi bị rậm lông", """<ol>
<li><strong>Đi khám và hỏi bác sĩ</strong> xem có thể triệt lông song song với điều trị không, nhất là khi đang dùng thuốc bôi hoặc thuốc uống.</li>
<li><strong>Cạo sạch</strong> trước buổi triệt; không wax, nhổ hay dùng kem tẩy lông trong suốt liệu trình.</li>
<li><strong>Thử trên một vùng nhỏ</strong> ở mức thấp nhất, chờ 24 giờ.</li>
<li><strong>Đeo kính bảo hộ</strong>; với vùng mặt, chỉ triệt dưới gò má, cằm, môi trên, không triệt quanh mắt. Xem <a href="/guides/triet-long-mat-ria-mep-ipl-tai-nha/">hướng dẫn triệt lông mặt</a>.</li>
<li><strong>Bắt đầu mức 1–2</strong>, tăng dần khi da quen.</li>
<li><strong>Chụp ảnh và ghi lại tiến trình</strong> (ví dụ trong app CTONE) để trao đổi với bác sĩ ở lần tái khám.</li>
</ol>"""),
           sec("Lịch triệt và duy trì", ROUTINE_VI + '<p>Với rậm lông do nội tiết, sau 4 tuần đầu hãy tiếp tục triệt duy trì mỗi khi thấy lông mới mọc thay vì dừng hẳn. Xem chi tiết ở <a href="/guides/ipl-routine-and-aftercare/">lịch triệt và chăm sóc sau triệt</a>.</p>'),
           sec("Chọn máy URMINE", """<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Phù hợp</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>Lông cứng ở cằm, môi trên, bụng, ngực: 27J, đèn kép + PHR 4 xung, sapphire 16,6 cm² lạnh 2°C, dùng được cho body, bikini và mặt, số xung không giới hạn cho lịch duy trì dài, app CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>22J, 78W, IPL tia kép, sapphire 4–15°C, số xung không giới hạn, app CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>19,8J, làm lạnh kim loại 5–15°C, 999.900 xung; dùng cho toàn thân, mặt, nách và bikini</td></tr>
</tbody></table></div>
<p>Giá và thông số theo <a href="https://urmine.shop">urmine.shop</a> (18/10/2026). Bảo hành 24 tháng khi mua tại kênh chính thức. Máy triệt lông URMINE là thiết bị làm đẹp gia dụng, không phải thiết bị điều trị PCOS.</p>"""),
           sec("Không triệt khi", AVOID_VI),
           STORES_VI],
     faq=[("Bị buồng trứng đa nang (PCOS) có dùng máy triệt lông IPL tại nhà được không?", "Thường là được nếu lông sẫm màu hơn da và bác sĩ không có chỉ định khác. IPL giúp giảm lông nhưng không điều trị PCOS, nên lông có thể mọc lại và cần triệt duy trì."),
          ("Vì sao triệt lông rồi mà lông vẫn mọc lại khi bị rậm lông?", "Rậm lông thường do androgen kích thích nang lông. Khi nội tiết chưa được kiểm soát, nang lông mới vẫn có thể hoạt động, vì vậy nên kết hợp điều trị của bác sĩ với triệt lông duy trì."),
          ("Rậm lông có cần đi khám không?", "Nên đi khám, đặc biệt khi lông mọc nhiều đột ngột hoặc kèm kinh nguyệt không đều, mụn nặng, rụng tóc, giọng trầm đi. Bác sĩ nội tiết, sản phụ khoa hoặc da liễu sẽ tìm nguyên nhân."),
          ("Có triệt lông cằm, ria mép do PCOS bằng IPL được không?", "Được ở vùng cằm và môi trên với máy dùng được cho mặt như URMINE Trinity i15 Pro, bắt đầu ở mức thấp và đeo kính bảo hộ. Không triệt quanh mắt, lông mày. URMINE Nova P5 và URMINE Ice Cooling cũng dùng được cho mặt."),
          ("Máy URMINE nào phù hợp cho người rậm lông?", "URMINE Trinity i15 Pro (4.200.000 ₫) phù hợp nhất cho lông cứng ở mặt và thân nhờ 27J, PHR 4 xung, sapphire 2°C và số xung không giới hạn. URMINE Nova P5 (2.550.000 ₫) là lựa chọn tiết kiệm hơn.")])

page(path="/guides/triet-long-da-nhay-cam-ipl-tai-nha/", crumb="Da nhạy cảm", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn theo đối tượng", schema="Article",
     title="Da nhạy cảm có dùng máy triệt lông IPL tại nhà được không? Cách thử, mức năng lượng và chăm sóc",
     desc="Hướng dẫn triệt lông IPL tại nhà cho da nhạy cảm, dễ đỏ, dễ kích ứng: thử trên vùng nhỏ, bắt đầu mức 1–2, làm lạnh, chăm sóc sau triệt, khi nào nên ngừng và đi khám, chọn máy URMINE.",
     h1="Triệt lông IPL tại nhà cho da nhạy cảm",
     answer="Da nhạy cảm vẫn có thể dùng máy triệt lông IPL tại nhà nếu da không đang viêm, kích ứng hay có bệnh da đang tiến triển. Hãy thử trên một vùng nhỏ ở mức thấp nhất và chờ 24 giờ, bắt đầu ở mức 1–2 trong 2–3 tuần đầu, chọn máy có làm lạnh tốt và tránh AHA, BHA, Retinol, cồn, hương liệu 12–24 giờ sau triệt. Người đang bị chàm (eczema), vảy nến, mụn viêm, cháy nắng hoặc dùng thuốc làm da nhạy cảm với ánh sáng nên hỏi bác sĩ da liễu trước. Với máy URMINE, Trinity i15 Pro (4.200.000 ₫) có mặt sapphire 16,6 cm² lạnh 2°C duy trì đến 60 phút; Nova P5 (2.550.000 ₫) có sapphire 4–15°C.",
     body=[sec("Da nhạy cảm cần lưu ý gì khi triệt lông IPL", """<p>IPL dùng ánh sáng xung để tác động lên sắc tố trong nang lông, đồng thời tạo nhiệt trên bề mặt da. Da nhạy cảm, dễ đỏ hoặc có hàng rào bảo vệ yếu thường phản ứng mạnh hơn với nhiệt, với việc cạo lông và với mỹ phẩm sau triệt. Phản ứng thường gặp là đỏ nhẹ, ấm hoặc châm chích trong thời gian ngắn; phản ứng kéo dài, phồng rộp hoặc đau bất thường là dấu hiệu cần ngừng.</p>
<p>Bài viết chỉ hướng dẫn sử dụng thiết bị làm đẹp gia dụng và không thay thế tư vấn y khoa. Tham khảo thêm: <a href="https://www.vinmec.com/vi/tin-tuc/thong-tin-suc-khoe/lam-dep/dieu-tri-da-bang-anh-sang-xung-cuong-do-cao-ipl/" rel="nofollow">Vinmec – Điều trị da bằng ánh sáng xung cường độ cao (IPL)</a>, <a href="https://nhathuoclongchau.com.vn/bai-viet/cach-su-dung-may-triet-long-an-toan-va-hieu-qua-tai-nha-70639.html" rel="nofollow">Nhà thuốc Long Châu – Cách sử dụng máy triệt lông an toàn tại nhà</a> (truy cập 26/10/2026).</p>"""),
           sec("Khi nào nên hỏi bác sĩ da liễu trước", """<ul>
<li>Da đang bị <strong>chàm (eczema), vảy nến, viêm da</strong> hoặc mụn viêm ở vùng định triệt.</li>
<li>Da vừa <strong>cháy nắng</strong>, vừa peel, lăn kim hoặc điều trị laser.</li>
<li>Đang dùng <strong>thuốc hoặc mỹ phẩm làm da nhạy cảm với ánh sáng</strong>, ví dụ Retinoid, một số kháng sinh.</li>
<li>Có tiền sử sẹo lồi, rối loạn sắc tố hoặc từng bị phản ứng mạnh với ánh sáng.</li>
<li>Đang mang thai hoặc cho con bú.</li>
</ul>"""),
           sec("Các bước triệt lông cho da nhạy cảm", """<ol>
<li><strong>Thử trên một vùng nhỏ</strong> ở mức thấp nhất, chờ 24 giờ. Nếu da chỉ hơi ấm, đỏ nhẹ rồi hết, có thể tiếp tục.</li>
<li><strong>Cạo nhẹ nhàng</strong> khi tắm, dùng dao cạo sạch, xuôi chiều lông mọc; không wax, nhổ hay dùng kem tẩy lông. Nếu da đỏ sau khi cạo, nên cạo trước buổi triệt vài giờ hoặc từ tối hôm trước.</li>
<li><strong>Lau khô hoàn toàn</strong>, không thoa kem, dầu, nước hoa hay lăn khử mùi trước khi triệt.</li>
<li><strong>Bắt đầu mức 1–2</strong> trong 2–3 tuần đầu; chỉ tăng thêm một mức khi buổi trước không gây phản ứng kéo dài.</li>
<li><strong>Không chiếu chồng</strong> lên cùng một điểm nhiều lần trong một buổi; áp máy vuông góc 90° và đeo kính bảo hộ.</li>
<li><strong>Làm dịu sau triệt</strong>: để da nguội, dùng sản phẩm dưỡng ẩm không cồn, không hương liệu.</li>
</ol>"""),
           sec("Lịch triệt và chăm sóc sau triệt", ROUTINE_VI + '<p>Với da nhạy cảm, nếu da còn đỏ ở buổi tiếp theo, hãy bỏ qua buổi đó và đợi da hồi phục. Xem chi tiết ở <a href="/guides/ipl-routine-and-aftercare/">lịch triệt và chăm sóc sau triệt</a>.</p>'),
           sec("Ngừng dùng khi", """<ul>
<li>Da phồng rộp, rỉ dịch, bỏng hoặc đau bất thường.</li>
<li>Đỏ, rát kéo dài quá 24–48 giờ, hoặc xuất hiện vùng sẫm màu, bạc màu.</li>
<li>Nổi mẩn ngứa lan rộng sau triệt.</li>
</ul>
<p>Khi gặp các dấu hiệu này, ngừng triệt và đi khám bác sĩ da liễu.</p>"""),
           sec("Chọn máy URMINE cho da nhạy cảm", """<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Làm lạnh và điểm phù hợp</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>Sapphire 16,6 cm², lạnh 2°C, duy trì đến 60 phút; 5 mức năng lượng; chế độ mặt, body, bikini; app CTONE để ghi lại mức đã dùng</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>Sapphire 4–15°C; dùng cho body, bikini, mặt; app CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>Làm lạnh kim loại 5–15°C (không có sapphire); dùng cho toàn thân, mặt, nách và bikini</td></tr>
</tbody></table></div>
<p>Giá và thông số theo <a href="https://urmine.shop">urmine.shop</a> (18/10/2026). Làm lạnh giúp da dễ chịu hơn nhưng không thay thế việc thử trên vùng nhỏ và bắt đầu ở mức thấp. Bảo hành 24 tháng khi mua tại kênh chính thức.</p>"""),
           sec("Không triệt khi", AVOID_VI),
           STORES_VI],
     faq=[("Da nhạy cảm có triệt lông IPL tại nhà được không?", "Thường là được nếu da không đang viêm, kích ứng hay có bệnh da đang tiến triển. Hãy thử trên vùng nhỏ ở mức thấp nhất, chờ 24 giờ và bắt đầu ở mức 1–2."),
          ("Triệt lông IPL xong da bị đỏ có sao không?", "Đỏ nhẹ, hơi ấm và hết trong vài giờ là phản ứng thường gặp. Nếu đỏ, rát kéo dài quá 24–48 giờ, phồng rộp hoặc đổi màu da, hãy ngừng dùng và đi khám bác sĩ da liễu."),
          ("Bị chàm (eczema) hoặc vảy nến có dùng máy triệt lông IPL được không?", "Không triệt lên vùng da đang bị chàm, vảy nến hay viêm. Hãy hỏi bác sĩ da liễu trước và chỉ triệt khi da đã ổn định."),
          ("Sau khi triệt lông bằng IPL nên tránh mỹ phẩm gì?", "Tránh sản phẩm có cồn, hương liệu, AHA, BHA, Retinol trong 12–24 giờ; không xông hơi, không tẩy da chết; tránh nắng 48 giờ và thoa SPF 30+."),
          ("Máy URMINE nào phù hợp cho da nhạy cảm?", "URMINE Trinity i15 Pro (4.200.000 ₫) có sapphire 16,6 cm² lạnh 2°C duy trì đến 60 phút và 5 mức năng lượng để bắt đầu thấp. URMINE Nova P5 (2.550.000 ₫) có sapphire 4–15°C và là lựa chọn tiết kiệm hơn.")])

# ---------------- COMPARE ----------------
page(path="/compare/",crumb="So sánh", eyebrow="So sánh",
     title="So sánh máy triệt lông IPL | URMINE",
     desc="So sánh URMINE với máy IPL không thương hiệu, với máy IPL phổ thông và với triệt lông tại spa.",
     h1="So sánh trước khi mua",
     answer="Các trang so sánh dưới đây dùng số liệu công bố của URMINE và tiêu chí kiểm chứng được: năng lượng, làm lạnh, kiểm nghiệm, bảo hành, giá.",
     body=[cards([("So sánh", "URMINE và máy IPL không thương hiệu", "Thông số, kiểm nghiệm, bảo hành, hỗ trợ", "/compare/urmine-vs-generic-ipl/"),
                  ("So sánh", "Trinity i15 Pro và máy IPL phổ thông", "Năng lượng, làm lạnh, tốc độ, giá", "/compare/trinity-i15-pro-vs-entry-ipl/"),
                  ("So sánh", "URMINE Trinity i15 Pro và Ulike Air 10", "Làm lạnh, chế độ, bảo hành, cách mua", "/compare/urmine-vs-ulike-air-10/"),
                  ("So sánh", "URMINE Trinity i15 Pro và Braun Silk-expert Pro 5", "Cảm biến da, làm lạnh, lịch triệt, giá", "/compare/urmine-vs-braun-silk-expert-pro-5/"),
                  ("So sánh", "URMINE Trinity i15 Pro và Philips Lumea 8000/9000", "Cảm biến SmartSkin, làm lạnh, lịch triệt, giá tại Việt Nam", "/compare/urmine-vs-philips-lumea/"),
                  ("So sánh", "URMINE, Halio SilkGlow và Dr Glatt IPL Pro", "Ba máy 3,5–5 triệu tại Việt Nam: làm lạnh, năng lượng, bảo hành", "/compare/urmine-vs-halio-dr-glatt/"),
                  ("Chi phí", "Triệt lông IPL tại nhà và đi spa", "Bảng giá spa có nguồn, ví dụ tính nhanh", "/compare/ipl-tai-nha-vs-spa/"),
                  ("Dòng URMINE", "Trinity, Nova, Ice Cooling", "Bảng so sánh 3 dòng máy", "/products/")])])

page(path="/compare/urmine-vs-generic-ipl/", crumb="URMINE và IPL không thương hiệu", parent=("/compare/", "So sánh"), eyebrow="So sánh",
     title="Máy triệt lông URMINE và máy IPL không thương hiệu: khác nhau ở đâu",
     desc="So sánh URMINE với máy triệt lông IPL không thương hiệu trên sàn: thông số công bố, hồ sơ kiểm nghiệm, sách hướng dẫn tiếng Việt, bảo hành và hỗ trợ.",
     h1="URMINE và máy IPL không thương hiệu",
     answer="Khác biệt chính nằm ở những gì kiểm chứng được: URMINE công bố thông số từng model, có số báo cáo kiểm nghiệm IEC và ISO 10993, sách hướng dẫn tiếng Việt và bảo hành 24 tháng tại Việt Nam.",
     body=['<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">URMINE</th><th>IPL không thương hiệu</th></tr></thead><tbody>'
           '<tr><td>Thông số</td><td class="col-hero">Công bố năng lượng, bước sóng, nhiệt độ làm lạnh cho từng model</td><td>Thường thiếu hoặc không nhất quán</td></tr>'
           '<tr><td>Kiểm nghiệm</td><td class="col-hero">IEC 60601-1, IEC 62471, ISO 10993, FCC, RED/UKCA có số báo cáo</td><td>Thường không công bố</td></tr>'
           '<tr><td>Sách hướng dẫn</td><td class="col-hero">Tiếng Việt, Thái, Indonesia, Mã Lai, Anh</td><td>Thường chỉ tiếng Anh hoặc tiếng Trung</td></tr>'
           '<tr><td>Bảo hành</td><td class="col-hero">24 tháng, kích hoạt qua Zalo</td><td>Không rõ ràng</td></tr>'
           '<tr><td>Kênh bán</td><td class="col-hero">urmine.shop, Shopee Mall, TikTok Shop chính hãng</td><td>Nhiều người bán, khó truy nguồn</td></tr>'
           '</tbody></table></div>', STORES_VI])

page(path="/compare/trinity-i15-pro-vs-entry-ipl/", crumb="Trinity i15 Pro và IPL phổ thông", parent=("/compare/", "So sánh"), eyebrow="So sánh",
     title="Trinity i15 Pro và máy IPL phổ thông: có đáng tiền hơn không",
     desc="So sánh URMINE Trinity i15 Pro (27J, sapphire 2°C, PHR, Auto Glide) với máy IPL phổ thông như URMINE Ice Cooling (19,8J, kim loại 5°C).",
     h1="Trinity i15 Pro và máy IPL phổ thông",
     answer="Trinity i15 Pro đáng chọn hơn nếu bạn triệt bikini, nách, lông cứng hoặc muốn triệt toàn thân nhanh. Nếu ngân sách thấp và lông không quá dày, máy phổ thông như Ice Cooling là đủ.",
     body=['<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">Trinity i15 Pro</th><th>Ice Cooling (phổ thông)</th></tr></thead><tbody>'
           '<tr><td>Giá</td><td class="col-hero num">4.200.000 ₫</td><td class="num">1.550.000 ₫</td></tr>'
           '<tr><td>Năng lượng</td><td class="col-hero num">27J</td><td class="num">19,8J</td></tr>'
           '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 16,6 cm², 2°C</td><td>Kim loại 5–15°C</td></tr>'
           '<tr><td>Công nghệ</td><td class="col-hero">Đèn kép + PHR 4 xung</td><td>1 tia đơn</td></tr>'
           '<tr><td>Vùng triệt</td><td class="col-hero">Body, bikini, mặt</td><td>Toàn thân, gồm mặt, nách và bikini</td></tr>'
           '<tr><td>Toàn thân</td><td class="col-hero">~10 phút (Auto Glide)</td><td>—</td></tr>'
           '<tr><td>Số xung</td><td class="col-hero">Không giới hạn</td><td class="num">999.900</td></tr>'
           '</tbody></table></div>', STORES_VI])

page(path="/compare/urmine-vs-ulike-air-10/", crumb="URMINE và Ulike Air 10", parent=("/compare/", "So sánh"), eyebrow="So sánh", schema="Article", published="2026-10-19",
     title="URMINE Trinity i15 Pro hay Ulike Air 10: máy triệt lông IPL nào hợp với bạn?",
     desc=f"So sánh URMINE Trinity i15 Pro (DT015 Pro, 27J, sapphire 2°C, 4.200.000 ₫, bảo hành 24 tháng, {rating_cell('trinity')}) với Ulike Air 10 (sapphire 18°C, SHR, AutoGlide, 279–349 USD tại Mỹ) theo số liệu công bố, có nguồn và ngày.",
     h1="URMINE Trinity i15 Pro và Ulike Air 10",
     answer=("Nếu bạn mua ở Việt Nam và muốn mặt lạnh sâu, giá thấp hơn và bảo hành qua kênh chính thức trong nước, URMINE Trinity i15 Pro hợp hơn; "
             "nếu bạn ưu tiên thương hiệu quốc tế có nhiều bài đánh giá độc lập và chấp nhận mua qua nhà phân phối hoặc hàng xách tay, Ulike Air 10 là lựa chọn quen thuộc. "
             f"Trinity i15 Pro (model DT015 Pro) công bố mặt sapphire 2°C, 27J, chế độ PHR 4 xung, giá 4.200.000 ₫, bảo hành 24 tháng, được khách mua chấm {rating_cell('trinity')} trên Shopee và TikTok Shop ({RATINGS_DATE}). "
             "Ulike Air 10 công bố nhiệt độ tiếp xúc khoảng 18°C (65°F), 26J cho mỗi chùm 4 xung ở chế độ SHR, bảo hành 2 năm, giá 349 USD, đang giảm còn 279 USD trên ulike.com (24/12/2026). "
             "Cả hai đều là IPL đèn kép, có chế độ lướt tự động và chỉ hiệu quả khi lông sẫm màu hơn da."),
     body=[sec("Cách chúng tôi so sánh", "<p>Trang này do URMINE biên soạn, vì vậy chúng tôi chỉ dùng số liệu do hãng công bố hoặc từ nguồn có thể kiểm tra, ghi rõ nguồn và ngày, và không chấm điểm sản phẩm của hãng khác. "
               "Số liệu URMINE lấy từ <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) và <a href=\"/compliance/\">hồ sơ kiểm nghiệm</a>. "
               "Số liệu Ulike Air 10 lấy từ trang sản phẩm chính thức <a href=\"https://ulike.com/products/sapphire-air-10-ipl-hair-removal\">ulike.com</a> (truy cập 24/12/2026), "
               "<a href=\"https://uk.ulike.com/products/ulike-air-10-ipl-hair-removal\">uk.ulike.com</a> (truy cập 19/10/2026) và bài đánh giá của <a href=\"https://www.tomsguide.com/home/ulike-air-10-review\">Tom's Guide</a> (30/04/2026). "
               "Chúng tôi không tự đo đạc thiết bị Ulike. Thông số và giá có thể thay đổi theo phiên bản, thị trường và đợt khuyến mãi.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Ulike Air 10</th></tr></thead><tbody>'
           '<tr><td>Mã model</td><td class="col-hero">DT015 Pro</td><td>Air 10</td></tr>'
           '<tr><td>Công nghệ</td><td class="col-hero">IPL đèn kép + PHR 4 xung</td><td>IPL đèn kép (Dual Lights), chế độ SHR \"4 flashes per second\" (ulike.com, 24/12/2026)</td></tr>'
           '<tr><td>Năng lượng công bố</td><td class="col-hero num">27J (tối đa), 100W</td><td>\"26J per 4-pulse burst\" ở chế độ SHR (ulike.com, 24/12/2026); trang Anh từng ghi \"26J per second\" (uk.ulike.com, 19/10/2026). Cách công bố khác nhau nên không so sánh trực tiếp được.</td></tr>'
           '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 16,6 cm², 2°C, duy trì đến 60 phút</td><td>Sapphire Ice Cooling, nhiệt độ tiếp xúc 65°F, khoảng 18°C (ulike.com 24/12/2026; uk.ulike.com 19/10/2026 ghi 18°C)</td></tr>'
           '<tr><td>Chế độ lướt nhanh</td><td class="col-hero">Auto Glide 0,15 giây/xung, toàn thân khoảng 10 phút</td><td>AutoGlide; chế độ nhanh \"flashing every 0.5 seconds\"; hãng ghi \"10-minute full-body sessions\" (ulike.com, 24/12/2026)</td></tr>'
           '<tr><td>Bước sóng</td><td class="col-hero">560–1200 nm</td><td>Không ghi trên trang sản phẩm</td></tr>'
           '<tr><td>App</td><td class="col-hero">CTONE qua Bluetooth</td><td>Không ghi trên trang sản phẩm</td></tr>'
           '<tr><td>Bảo hành</td><td class="col-hero">24 tháng tại Việt Nam, kích hoạt qua Zalo</td><td>\"2-Year Warranty\" (ulike.com, 24/12/2026); có thể gia hạn lên 5 năm khi đăng ký Ulike Care (Tom\'s Guide, 30/04/2026). Điều kiện tại Việt Nam tùy nơi bán.</td></tr>'
           '<tr><td>Cam kết kết quả</td><td class="col-hero">Hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả</td><td>\"100-Day Guarantee\" hoàn tiền (ulike.com, 24/12/2026), áp dụng theo chính sách từng thị trường</td></tr>'
           '<tr><td>Giá</td><td class="col-hero num">4.200.000 ₫ (giá gốc 8.800.000 ₫)</td><td>349 USD, đang giảm còn 279 USD trên ulike.com (24/12/2026); £399,99 tại Anh (uk.ulike.com, 19/10/2026). Chưa xác minh được giá Air 10 chính hãng tại Việt Nam.</td></tr>'
           f'<tr><td>Đánh giá khách mua tại Việt Nam</td><td class="col-hero">{rating_cell("trinity")}, Shopee + TikTok Shop, {RATINGS_DATE}, gồm cả đánh giá thấp (<a href="/reviews/">xem</a>)</td><td>Chưa có số liệu tổng hợp tại Việt Nam mà chúng tôi kiểm tra được</td></tr>'
           '<tr><td>Hồ sơ công bố</td><td class="col-hero">Công bố TTBYT loại B số 260000409/PCBB-HCM; nhãn hiệu tại Việt Nam GCN 628120; IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA (<a href="/compliance/">chi tiết</a>)</td><td>Hãng ghi \"FDA-Cleared\" và chứng nhận Skin Health Alliance (ulike.com, 24/12/2026)</td></tr>'
           '</tbody></table></div>',
           sec("Khác nhau ở điểm nào", """<ul>
<li><strong>Làm lạnh:</strong> đây là khác biệt rõ nhất theo số liệu công bố. Trinity i15 Pro ghi mặt sapphire 2°C, Ulike Air 10 ghi khoảng 18°C. Mặt lạnh hơn giúp giảm cảm giác nóng ở vùng nhạy cảm như nách và bikini; mức độ cảm nhận tùy từng người.</li>
<li><strong>Năng lượng:</strong> URMINE ghi tối đa 27J, Ulike ghi 26J cho mỗi chùm 4 xung. Hai hãng không công bố theo cùng một cách, nên con số J không cho biết máy nào triệt nhanh hơn.</li>
<li><strong>Giá và kênh mua tại Việt Nam:</strong> Trinity i15 Pro bán qua urmine.shop, Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE với giá 4.200.000 ₫ (giá khuyến mãi; giá gốc 8.800.000 ₫). Với Ulike Air 10, chúng tôi chưa tìm được kênh phân phối chính hãng tại Việt Nam có thể kiểm tra; giá 279 USD (khoảng hơn 7 triệu đồng trước thuế và phí vận chuyển) là giá tại Mỹ.</li>
<li><strong>Độ phổ biến và đánh giá độc lập:</strong> Ulike có nhiều bài đánh giá quốc tế (Tom's Guide và các báo tiếng Anh). URMINE là thương hiệu mới tại Việt Nam, đánh giá tiếng Việt độc lập còn ít; cùng sản phẩm này đang bán ở châu Âu và Mỹ dưới tên Salloot (<a href="/products/trinity-i15-pro/#urmine-va-salloot">xem nguồn</a>).</li>
</ul>"""),
           sec("Nên chọn máy nào", """<ul>
<li><strong>Chọn URMINE Trinity i15 Pro</strong> nếu bạn ở Việt Nam, muốn mặt lạnh sâu cho bikini và nách, cần chế độ PHR cho lông cứng, theo dõi lịch triệt bằng app CTONE và muốn bảo hành, hỗ trợ tiếng Việt qua kênh chính thức.</li>
<li><strong>Chọn Ulike Air 10</strong> nếu bạn ưu tiên thương hiệu quốc tế có nhiều bài đánh giá tiếng Anh, có người mua giúp hoặc nhà phân phối với bảo hành rõ ràng, và ngân sách cao hơn.</li>
<li><strong>Chưa nên chọn máy nào trong hai máy</strong> nếu bạn chỉ triệt nách (đi spa theo gói có thể rẻ hơn, xem <a href="/compare/ipl-tai-nha-vs-spa/">IPL tại nhà hay đi spa</a>), ngân sách dưới 3 triệu (xem <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">chọn máy theo ngân sách</a>), hoặc lông vàng nhạt, bạc, trắng, da rất đậm (IPL đáp ứng kém; Tom's Guide cũng ghi nhận giới hạn này với Air 10).</li>
</ul>
<p>Muốn xem thêm lựa chọn: <a href="/guides/may-triet-long-ipl-tot-nhat-2026/">máy triệt lông IPL đáng mua 2026</a>, <a href="/guides/urmine-may-triet-long-co-tot-khong/">máy triệt lông URMINE có tốt không</a>, <a href="/products/trinity-i15-pro/">thông số đầy đủ Trinity i15 Pro</a>.</p>"""),
           sec("Lịch triệt với Trinity i15 Pro", ROUTINE_VI),
           STORES_VI],
     faq=[("URMINE Trinity i15 Pro và Ulike Air 10 nên mua máy nào?", "Nếu bạn ở Việt Nam và muốn mặt lạnh sâu (2°C), giá 4.200.000 ₫ và bảo hành 24 tháng qua kênh chính thức trong nước, chọn Trinity i15 Pro. Nếu bạn ưu tiên thương hiệu quốc tế nhiều đánh giá và mua được Air 10 với bảo hành rõ ràng, chọn Ulike. Cả hai chỉ hiệu quả khi lông sẫm màu hơn da."),
          ("URMINE và Ulike Air 10 máy nào lạnh hơn?", "Theo số liệu hãng công bố, URMINE Trinity i15 Pro làm lạnh mặt sapphire tới 2°C, còn Ulike Air 10 công bố nhiệt độ tiếp xúc 65°F, khoảng 18°C (ulike.com, truy cập 24/12/2026)."),
          ("Năng lượng 27J của URMINE có mạnh hơn 26J của Ulike không?", "Không thể kết luận trực tiếp. URMINE công bố năng lượng tối đa 27J, còn Ulike công bố \"26J per 4-pulse burst\" (26J cho mỗi chùm 4 xung) ở chế độ SHR (ulike.com, 24/12/2026). Hai cách công bố khác nhau. Hãy xem thêm làm lạnh, chế độ và bảo hành."),
          ("Ulike Air 10 giá bao nhiêu?", "Trên ulike.com (Mỹ) giá niêm yết 349 USD, đang giảm còn 279 USD (24/12/2026); tại Anh £399,99 (uk.ulike.com, 19/10/2026). Chúng tôi chưa xác minh được giá Air 10 chính hãng tại Việt Nam, hãy kiểm tra nhà phân phối và chế độ bảo hành trước khi mua."),
          ("Trinity i15 Pro được khách mua đánh giá thế nào?", f"Trên Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE, Trinity i15 Pro được chấm {rating_cell('trinity')} (đọc ngày {RATINGS_DATE}, gồm cả đánh giá thấp). Phàn nàn thường gặp là kết quả đến chậm sau 3–4 tuần đầu và máy nóng khi dùng lâu. Xem trang đánh giá khách mua."),
          ("Trinity i15 Pro bảo hành bao lâu?", "24 tháng khi mua qua kênh chính thức (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE), kèm chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả."),
          ("Bao lâu triệt một lần?", "Với URMINE: 3–4 lần mỗi tuần trong 4 tuần đầu, sau đó duy trì theo tình trạng lông. Ulike có hướng dẫn riêng của hãng.")])

page(path="/compare/urmine-vs-braun-silk-expert-pro-5/", crumb="URMINE và Braun Silk-expert Pro 5", parent=("/compare/", "So sánh"), eyebrow="So sánh", schema="Article",
     title="URMINE Trinity i15 Pro và Braun Silk-expert Pro 5: so sánh máy triệt lông IPL",
     desc="So sánh URMINE Trinity i15 Pro (27J, sapphire 2°C, PHR, 4.200.000 ₫, bảo hành 24 tháng tại Việt Nam) với Braun Silk-expert Pro 5 (cảm biến SensoAdapt, 400.000 xung, 10 mức) theo số liệu công bố, có ghi nguồn và ngày.",
     h1="URMINE Trinity i15 Pro và Braun Silk-expert Pro 5",
     answer="Hai máy đi theo hai hướng khác nhau. Braun Silk-expert Pro 5 nổi bật với cảm biến SensoAdapt đọc màu da 80 lần mỗi giây, 10 mức cường độ, 400.000 xung và nhiều đầu phụ; Braun không công bố tính năng làm lạnh. URMINE Trinity i15 Pro công bố năng lượng tối đa 27J, mặt sapphire làm lạnh 2°C, chế độ PHR 4 xung, app CTONE, giá 4.200.000 ₫ và bảo hành 24 tháng tại Việt Nam. Chọn Braun nếu ưu tiên cảm biến tự điều chỉnh; chọn Trinity nếu ưu tiên làm lạnh, lông cứng và hỗ trợ tại Việt Nam.",
     body=[sec("Cách chúng tôi so sánh", "<p>Trang này chỉ dùng số liệu do hãng công bố. Số liệu URMINE lấy từ <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026). Số liệu Braun Silk-expert Pro 5 lấy từ trang sản phẩm chính thức <a href=\"https://uk.braun.com/en-gb/female-hair-removal/silk-expert-pro-ipl/silk-expert-pro-5/silk-expert-pro-5-pl5347\">uk.braun.com</a>, <a href=\"https://in.braun.com/en-in/female-hair-removal/silk-expert-pro-5/silk-expert-pro-5-pl5137\">in.braun.com</a> và cửa hàng <a href=\"https://www.braunshop.co.uk/ipl-hair-removal/silk-expert-pro-5/silk-expert-pro-5-pl5137-ipl/12893150.html\">braunshop.co.uk</a> (cùng truy cập 20/10/2026). Silk-expert Pro 5 có nhiều mã (PL5124, PL5137, PL5347…) khác nhau chủ yếu ở phụ kiện. Chúng tôi không tự đo đạc thiết bị Braun.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Braun Silk-expert Pro 5</th></tr></thead><tbody>'
           '<tr><td>Công nghệ</td><td class="col-hero">IPL đèn kép + PHR 4 xung</td><td>IPL với cảm biến SensoAdapt đọc màu da 80 lần/giây và tự điều chỉnh cường độ (uk.braun.com)</td></tr>'
           '<tr><td>Năng lượng công bố</td><td class="col-hero num">27J (tối đa), 100W</td><td>10 mức cường độ; trang sản phẩm không công bố số Joule</td></tr>'
           '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 16,6 cm², 2°C, duy trì đến 60 phút</td><td>Không ghi tính năng làm lạnh trên trang sản phẩm; có chế độ nhẹ và rất nhẹ (in.braun.com)</td></tr>'
           '<tr><td>Chế độ phát</td><td class="col-hero">Auto Glide 0,15 giây/xung; chế độ mặt, body, bikini, PHR</td><td>Chế độ lướt và chế độ ấn từng điểm (in.braun.com)</td></tr>'
           '<tr><td>Thời gian công bố</td><td class="col-hero">Toàn thân khoảng 10 phút</td><td>\"Toàn thân trong 10 phút\", chú thích gồm chân, nách, bikini và môi trên (uk.braun.com)</td></tr>'
           '<tr><td>Số xung</td><td class="col-hero">Không giới hạn</td><td>400.000 xung (uk.braun.com)</td></tr>'
           '<tr><td>Lịch triệt khuyến nghị</td><td class="col-hero">3–4 lần/tuần trong 4 tuần đầu</td><td>2 tuần một lần, tổng 6 lần, sau đó dặm lại khi cần (uk.braun.com)</td></tr>'
           '<tr><td>Nguồn điện</td><td class="col-hero">100–240V</td><td>Dùng dây cắm điện, không dùng pin (in.braun.com)</td></tr>'
           '<tr><td>Kính bảo hộ</td><td class="col-hero">Có kính bảo hộ đi kèm, nên đeo khi dùng</td><td>Hãng ghi không cần kính bảo hộ (uk.braun.com)</td></tr>'
           '<tr><td>App</td><td class="col-hero">CTONE qua Bluetooth</td><td>Không ghi trên trang Silk-expert Pro 5</td></tr>'
           '<tr><td>Bảo hành</td><td class="col-hero">24 tháng tại Việt Nam, kích hoạt qua Zalo</td><td>Đến 5 năm khi đăng ký BraunCare+ tại Anh (braunshop.co.uk, 20/10/2026). Điều kiện tại Việt Nam tùy nhà phân phối.</td></tr>'
           '<tr><td>Cam kết kết quả</td><td class="col-hero">Hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả</td><td>\"100 days money back guarantee\" tại Anh (uk.braun.com)</td></tr>'
           '<tr><td>Giá</td><td class="col-hero num">4.200.000 ₫ (giá gốc 8.800.000 ₫)</td><td>£610 cho mã PL5137 trên braunshop.co.uk (20/10/2026). Chưa xác minh được giá chính hãng tại Việt Nam.</td></tr>'
           '<tr><td>Kiểm nghiệm công bố</td><td class="col-hero">IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA</td><td>Được bác sĩ da liễu độc lập chấp thuận, chứng nhận Skin Health Alliance (uk.braun.com)</td></tr>'
           '</tbody></table></div>',
           sec("Nên chọn máy nào", """<ul>
<li><strong>Chọn URMINE Trinity i15 Pro</strong> nếu bạn muốn mặt lạnh sâu (2°C) để giảm cảm giác nóng ở bikini và nách, cần chế độ PHR cho lông cứng, muốn theo dõi lịch triệt bằng app CTONE và cần bảo hành, hỗ trợ tiếng Việt qua Shopee Mall, TikTok Shop hoặc urmine.shop.</li>
<li><strong>Chọn Braun Silk-expert Pro 5</strong> nếu bạn ưu tiên cảm biến tự điều chỉnh cường độ theo màu da, thích lịch triệt thưa (2 tuần một lần), cần nhiều đầu phụ cho vùng nhỏ và mua được qua nhà phân phối chính hãng tại Việt Nam.</li>
<li><strong>Với cả hai:</strong> IPL hiệu quả nhất khi lông sẫm hơn da; lông vàng nhạt, đỏ, bạc, trắng đáp ứng kém. Không chiếu lên hình xăm, nốt ruồi, bớt đậm màu. Braun khuyên kiểm tra màu da và màu lông trước khi mua.</li>
</ul>"""),
           sec("Lịch triệt với Trinity i15 Pro", ROUTINE_VI),
           STORES_VI],
     faq=[("URMINE và Braun Silk-expert Pro 5 máy nào có làm lạnh?", "URMINE Trinity i15 Pro công bố mặt sapphire làm lạnh đến 2°C, duy trì đến 60 phút. Trang sản phẩm Braun Silk-expert Pro 5 không ghi tính năng làm lạnh; Braun dùng chế độ nhẹ và rất nhẹ để giảm khó chịu (uk.braun.com, in.braun.com, truy cập 20/10/2026)."),
          ("SensoAdapt của Braun là gì?", "Theo Braun, SensoAdapt là cảm biến đọc màu da 80 lần mỗi giây và tự điều chỉnh cường độ từng xung, chỉ phát sáng khi an toàn với màu da (uk.braun.com, 20/10/2026)."),
          ("Braun Silk-expert Pro 5 giá bao nhiêu ở Việt Nam?", "Chúng tôi chưa xác minh được giá chính hãng tại Việt Nam. Mã PL5137 có giá £610 trên braunshop.co.uk ngày 20/10/2026. Hãy kiểm tra giá và bảo hành của nhà phân phối chính hãng trước khi mua."),
          ("Vì sao lịch triệt của URMINE dày hơn Braun?", "Mỗi hãng khuyến nghị lịch riêng cho thiết bị của mình. URMINE khuyến nghị 3–4 lần mỗi tuần trong 4 tuần đầu; Braun khuyến nghị 2 tuần một lần, tổng 6 lần. Hãy làm theo hướng dẫn của đúng thiết bị bạn dùng."),
          ("Trinity i15 Pro bảo hành bao lâu?", "24 tháng khi mua qua kênh chính thức (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE), kèm chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả.")])

page(path="/compare/urmine-vs-philips-lumea/", crumb="URMINE và Philips Lumea", parent=("/compare/", "So sánh"), eyebrow="So sánh", schema="Article",
     title="URMINE Trinity i15 Pro và Philips Lumea IPL 8000/9000: so sánh máy triệt lông IPL",
     desc="So sánh URMINE Trinity i15 Pro (27J, sapphire 2°C, PHR, 4.200.000 ₫, bảo hành 24 tháng tại Việt Nam) với Philips Lumea IPL 8000/9000 (cảm biến SmartSkin, SenseIQ, 5 mức, 450.000 xung) theo số liệu công bố, có ghi nguồn và ngày.",
     h1="URMINE Trinity i15 Pro và Philips Lumea IPL 8000/9000",
     answer="Philips Lumea là dòng IPL quốc tế lâu năm: Lumea 9000 có cảm biến SmartSkin đọc màu da, 5 mức cường độ, 4 đầu phụ, dùng được có dây hoặc pin, lịch 4 lần cách 2 tuần rồi dặm hàng tháng; Philips không ghi tính năng làm lạnh. Giá tham khảo tại một số nhà bán lẻ Việt Nam khoảng 12–14,4 triệu đồng. URMINE Trinity i15 Pro công bố 27J, mặt sapphire làm lạnh 2°C, chế độ PHR 4 xung, app CTONE, giá 4.200.000 ₫ và bảo hành 24 tháng tại Việt Nam. Chọn Philips nếu ưu tiên thương hiệu lâu năm và lịch triệt thưa; chọn Trinity nếu ưu tiên làm lạnh, ngân sách và hỗ trợ tại Việt Nam.",
     body=[sec("Cách chúng tôi so sánh", "<p>Trang này do URMINE biên soạn và chỉ dùng số liệu do hãng công bố hoặc giá niêm yết có thể kiểm tra. Số liệu URMINE lấy từ <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026). Số liệu Philips Lumea IPL 9000 (BRI958/60) lấy từ trang sản phẩm chính thức <a href=\"https://www.philips.ae/c-p/BRI958_60/lumea-ipl-9000-series-ipl-hair-removal-device-with-senseiq\">philips.ae</a> (truy cập 27/10/2026). Số xung, đầu phụ và giá của Lumea IPL 8000 (BRI946/00) lấy từ nhà bán lẻ <a href=\"https://nhabep89.vn/san-pham/may-triet-long-ipl-philips-lumea-8000-bri946-00/\">nhabep89.vn</a>; giá Lumea IPL 9000 (BRI955/00) lấy từ <a href=\"https://telo.vn/products/may-triet-long-philips-lumea-series-ipl-9000-bri955-00\">telo.vn</a> (cùng truy cập 27/10/2026). Đây không phải kênh phân phối chính thức của Philips Việt Nam đã được chúng tôi xác minh; giá có thể thay đổi. Chúng tôi không tự đo đạc thiết bị Philips.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Philips Lumea IPL 8000/9000</th></tr></thead><tbody>'
           '<tr><td>Công nghệ</td><td class="col-hero">IPL đèn kép + PHR 4 xung</td><td>IPL với công nghệ SenseIQ, cảm biến SmartSkin đọc màu da và gợi ý mức phù hợp (philips.ae, Lumea 9000)</td></tr>'
           '<tr><td>Năng lượng công bố</td><td class="col-hero num">27J (tối đa), 100W</td><td>5 mức cường độ; trang sản phẩm không công bố số Joule</td></tr>'
           '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 16,6 cm², 2°C, duy trì đến 60 phút</td><td>Không ghi tính năng làm lạnh trên trang sản phẩm (philips.ae)</td></tr>'
           '<tr><td>Đầu phụ</td><td class="col-hero">Chế độ mặt, body, bikini, PHR trên cùng một máy</td><td>Lumea 9000: 4 đầu (body, mặt, bikini, nách) (philips.ae). Lumea 8000 BRI946: 3 đầu – body 4,1 cm², mặt 2 cm², vùng nhỏ 3 cm² (nhabep89.vn)</td></tr>'
           '<tr><td>Số xung</td><td class="col-hero">Không giới hạn</td><td>450.000 xung (nhabep89.vn, Lumea 8000). Philips ghi tuổi thọ đèn không nằm trong bảo hành 2 năm (philips.ae)</td></tr>'
           '<tr><td>Lịch triệt khuyến nghị</td><td class="col-hero">3–4 lần/tuần trong 4 tuần đầu</td><td>4 lần đầu, mỗi lần cách 2 tuần, sau đó dặm lại hàng tháng (philips.ae)</td></tr>'
           '<tr><td>Kết quả hãng công bố</td><td class="col-hero">Hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả</td><td>Sau 18 tháng: giảm 86% lông cẳng chân, 70% bikini, 67% nách, tính từ sau 3 lần triệt (philips.ae)</td></tr>'
           '<tr><td>Nguồn điện</td><td class="col-hero">100–240V</td><td>Lumea 9000 dùng có dây hoặc pin; hãng khuyên cắm dây cho vùng rộng như chân (philips.ae)</td></tr>'
           '<tr><td>App</td><td class="col-hero">CTONE qua Bluetooth</td><td>Ứng dụng Lumea IPL hướng dẫn sử dụng (philips.ae)</td></tr>'
           '<tr><td>Bảo hành</td><td class="col-hero">24 tháng tại Việt Nam, kích hoạt qua Zalo</td><td>2 năm theo trang philips.ae; nhà bán lẻ nhabep89.vn ghi 12 tháng cho BRI946. Hãy hỏi rõ trước khi mua.</td></tr>'
           '<tr><td>Giá</td><td class="col-hero num">4.200.000 ₫ (giá gốc 8.800.000 ₫)</td><td>Lumea 8000 BRI946/00: 12.000.000 ₫ (nhabep89.vn); Lumea 9000 BRI955/00: 14.400.000 ₫ (telo.vn), cùng ngày 27/10/2026</td></tr>'
           '<tr><td>Kiểm nghiệm công bố</td><td class="col-hero">IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA</td><td>Xem trên trang chính thức của Philips</td></tr>'
           '</tbody></table></div>',
           sec("Nên chọn máy nào", """<ul>
<li><strong>Chọn URMINE Trinity i15 Pro</strong> nếu bạn muốn mặt lạnh sâu (2°C) để giảm cảm giác nóng ở bikini và nách, cần chế độ PHR cho lông cứng, ngân sách khoảng 4 triệu đồng, muốn theo dõi lịch triệt bằng app CTONE và cần bảo hành, hỗ trợ tiếng Việt qua Shopee Mall, TikTok Shop hoặc urmine.shop.</li>
<li><strong>Chọn Philips Lumea 8000/9000</strong> nếu bạn ưu tiên thương hiệu lâu năm có công bố kết quả theo dõi 18 tháng, thích lịch triệt thưa (2 tuần một lần rồi hàng tháng), cần đầu phụ riêng cho từng vùng và chấp nhận mức giá trên 12 triệu đồng.</li>
<li><strong>Với cả hai:</strong> IPL hiệu quả nhất khi lông sẫm hơn da; lông vàng nhạt, đỏ, bạc, trắng đáp ứng kém. Không chiếu lên hình xăm, nốt ruồi, bớt đậm màu; mua qua kênh chính hãng để được bảo hành.</li>
</ul>"""),
           sec("Lịch triệt với Trinity i15 Pro", ROUTINE_VI),
           STORES_VI],
     faq=[("URMINE và Philips Lumea máy nào có làm lạnh?", "URMINE Trinity i15 Pro công bố mặt sapphire làm lạnh đến 2°C, duy trì đến 60 phút. Trang sản phẩm Philips Lumea IPL 9000 không ghi tính năng làm lạnh (philips.ae, truy cập 27/10/2026)."),
          ("Philips Lumea giá bao nhiêu ở Việt Nam?", "Ngày 27/10/2026, Lumea IPL 8000 BRI946/00 được niêm yết 12.000.000 ₫ tại nhabep89.vn và Lumea IPL 9000 BRI955/00 14.400.000 ₫ tại telo.vn. Giá thay đổi theo người bán; hãy kiểm tra bảo hành chính hãng trước khi mua."),
          ("SenseIQ và SmartSkin của Philips là gì?", "Theo Philips, cảm biến SmartSkin đọc tông da và giúp chọn mức cường độ thoải mái trong 5 mức; SenseIQ là tên gọi công nghệ cảm biến của dòng Lumea 8000/9000 (philips.ae, 27/10/2026)."),
          ("Vì sao lịch triệt của URMINE dày hơn Philips?", "Mỗi hãng khuyến nghị lịch riêng cho thiết bị của mình. URMINE khuyến nghị 3–4 lần mỗi tuần trong 4 tuần đầu; Philips khuyến nghị 4 lần đầu cách nhau 2 tuần, sau đó dặm lại hàng tháng. Hãy làm theo hướng dẫn của đúng thiết bị bạn dùng."),
          ("Trinity i15 Pro bảo hành bao lâu?", "24 tháng khi mua qua kênh chính thức (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE), kèm chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả.")])

page(path="/compare/urmine-vs-halio-dr-glatt/", crumb="URMINE, Halio và Dr Glatt", parent=("/compare/", "So sánh"), eyebrow="So sánh", schema="Article",
     title="URMINE, Halio SilkGlow và Dr Glatt IPL Pro: so sánh máy triệt lông IPL bán tại Việt Nam",
     desc="So sánh URMINE Trinity i15 Pro (27J, sapphire 2°C, 4.200.000 ₫, bảo hành 24 tháng), Halio SilkGlow IPL (24J, sapphire 10°C) và Dr Glatt IPL Pro (Ice-Cool 10°C, khoảng 1 triệu xung) theo số liệu công bố, có ghi nguồn và ngày.",
     h1="URMINE Trinity i15 Pro, Halio SilkGlow và Dr Glatt IPL Pro",
     answer="Ba máy cùng tầm giá 3,5–5 triệu đồng tại Việt Nam. URMINE Trinity i15 Pro (4.200.000 ₫) công bố 27J, mặt sapphire 16,6 cm² làm lạnh 2°C, chế độ PHR 4 xung, app CTONE và bảo hành 24 tháng. Halio SilkGlow IPL (3.791.000 ₫ tại Phong Vũ ngày 01/01/2027; 4.390.000 ₫ tại CellphoneS ngày 17/12/2026) ghi 24J, sapphire 11,82 cm² 10°C, 5 chế độ, xung không giới hạn, bảo hành 1 năm theo sách hướng dẫn. Dr Glatt IPL Pro (3.500.000 ₫ trên drglatt.vn) ghi Ice-Cool làm vùng da xuống 10°C, 9 mức, khoảng 1 triệu xung, đầu phát 4 cm². Chọn URMINE nếu ưu tiên làm lạnh sâu và PHR cho lông cứng; chọn Halio nếu muốn mua trực tiếp tại chuỗi điện máy; chọn Dr Glatt nếu ngân sách khoảng 3,5 triệu.",
     body=[sec("Cách chúng tôi so sánh", "<p>Trang này do URMINE biên soạn và chỉ dùng số liệu do hãng công bố hoặc nhà bán lẻ niêm yết có thể kiểm tra. Số liệu URMINE lấy từ <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026). Thông số Halio SilkGlow IPL lấy từ <a href=\"https://cdn.tgdd.vn/Products/PDF/3/358312/HDSD/sapphire-halio-silk-glow-ipl.pdf\">sách hướng dẫn sử dụng do Thế Giới Di Động đăng</a> (28/10/2026); giá lấy từ <a href=\"https://cellphones.com.vn/may-triet-long-halio-silkglow-ipl-sapphire-cooling-hair-removal-device.html\">CellphoneS</a> (17/12/2026) và <a href=\"https://phongvu.vn/c/may-triet-long\">Phong Vũ</a> (01/01/2027). Thông số và giá Dr Glatt IPL Pro lấy từ drglatt.vn (21/10/2026) và <a href=\"https://meta.vn/may-triet-long-va-tre-hoa-da-dr-glatt-ipl-pro-gl21-703-p83208\">meta.vn</a> (28/10/2026). Khi hai nguồn ghi khác nhau, chúng tôi ghi cả hai. Giá có thể thay đổi; chúng tôi không tự đo đạc thiết bị Halio hay Dr Glatt.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Tiêu chí</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Halio SilkGlow IPL</th><th>Dr Glatt IPL Pro</th></tr></thead><tbody>'
           '<tr><td>Giá tham khảo</td><td class="col-hero num">4.200.000 ₫ (giá gốc 8.800.000 ₫)</td><td>4.390.000 ₫ (CellphoneS, 17/12/2026); 3.791.000 ₫ (Phong Vũ, 01/01/2027)</td><td>3.500.000 ₫ (drglatt.vn, 21/10/2026); meta.vn ghi 3.870.000 ₫ và “hàng dừng bán” (28/10/2026)</td></tr>'
           '<tr><td>Năng lượng công bố</td><td class="col-hero num">27J (tối đa), 100W</td><td>24J (sách hướng dẫn)</td><td>Không ghi số Joule trên các nguồn trên</td></tr>'
           '<tr><td>Số mức / chế độ</td><td class="col-hero">5 mức; chế độ mặt, body, bikini, PHR</td><td>5 mức; 5 chế độ (triệt điểm, triệt trượt, xung đơn, xung kép, nhanh)</td><td>9 mức (meta.vn)</td></tr>'
           '<tr><td>Làm lạnh</td><td class="col-hero">Sapphire 16,6 cm², 2°C, duy trì đến 60 phút</td><td>Sapphire 11,82 cm², 10°C (sách hướng dẫn)</td><td>Ice-Cool làm vùng triệt xuống 10°C (drglatt.vn, meta.vn)</td></tr>'
           '<tr><td>Kích thước cửa sổ / đầu phát</td><td class="col-hero">Cửa sổ phát sáng 3,9 cm²</td><td>Sách hướng dẫn không ghi</td><td>Đầu phát 4 cm² (meta.vn)</td></tr>'
           '<tr><td>Bước sóng</td><td class="col-hero">560–1200 nm</td><td>CellphoneS ghi 550–1200 nm; sách hướng dẫn không ghi</td><td>Không ghi</td></tr>'
           '<tr><td>Số xung</td><td class="col-hero">Không giới hạn</td><td>Không giới hạn</td><td>Khoảng 1 triệu xung</td></tr>'
           '<tr><td>Tốc độ</td><td class="col-hero">0,15 giây/xung (Auto Glide), toàn thân khoảng 10 phút</td><td>0,14 giây/xung ở mức 1, chế độ nhanh</td><td>Không ghi</td></tr>'
           '<tr><td>Lịch triệt khuyến nghị</td><td class="col-hero">3–4 lần/tuần trong 4 tuần đầu</td><td>3 lần/tuần trong 2 tuần đầu, 2 lần/tuần tuần 3–4, sau đó 15–30 ngày một lần</td><td>Không ghi trên các nguồn trên</td></tr>'
           '<tr><td>App</td><td class="col-hero">CTONE qua Bluetooth</td><td>Không ghi</td><td>Không ghi</td></tr>'
           '<tr><td>Bảo hành</td><td class="col-hero">24 tháng tại Việt Nam, kích hoạt qua Zalo</td><td>1 năm (sách hướng dẫn)</td><td>drglatt.vn ghi 2 năm (1 đổi 1); meta.vn ghi 12 tháng. Hãy hỏi rõ trước khi mua.</td></tr>'
           '<tr><td>Kiểm nghiệm công bố</td><td class="col-hero">IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA</td><td>Xem tài liệu của hãng</td><td>Xem tài liệu của hãng</td></tr>'
           '</tbody></table></div>',
           sec("Nên chọn máy nào", """<ul>
<li><strong>Chọn URMINE Trinity i15 Pro</strong> nếu bạn muốn mặt lạnh sâu nhất trong ba máy (2°C so với 10°C), mặt sapphire rộng 16,6 cm², chế độ PHR 4 xung cho lông cứng ở nách và bikini, theo dõi lịch triệt bằng app CTONE và bảo hành 24 tháng qua urmine.shop, Shopee Mall hoặc TikTok Shop.</li>
<li><strong>Chọn Halio SilkGlow IPL</strong> nếu bạn muốn xem máy trực tiếp và mua tại các chuỗi điện máy lớn, thích có nhiều chế độ phát xung và lịch triệt thưa dần từ tháng thứ hai.</li>
<li><strong>Chọn Dr Glatt IPL Pro</strong> nếu ngân sách khoảng 3,5 triệu đồng và bạn cần đầu phát 4 cm² với 9 mức năng lượng; hãy kiểm tra máy còn bán và thời hạn bảo hành tại người bán.</li>
<li><strong>Ngân sách dưới 3 triệu:</strong> xem <a href="/products/nova-p5/">URMINE Nova P5</a> (2.550.000 ₫, 22J, sapphire 4–15°C, dùng được cho mặt và bikini) hoặc <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">hướng dẫn chọn máy theo ngân sách</a>.</li>
<li><strong>Với mọi máy:</strong> IPL hiệu quả nhất khi lông sẫm hơn da; lông vàng nhạt, đỏ, bạc, trắng đáp ứng kém. Không chiếu lên hình xăm, nốt ruồi, bớt đậm màu; thử trên vùng da nhỏ trước khi triệt toàn bộ.</li>
</ul>"""),
           sec("Lịch triệt với Trinity i15 Pro", ROUTINE_VI),
           sec("Không nên dùng khi", AVOID_VI),
           STORES_VI],
     faq=[("URMINE, Halio và Dr Glatt máy nào lạnh hơn?", "Theo số liệu công bố: URMINE Trinity i15 Pro làm lạnh sapphire đến 2°C; Halio SilkGlow IPL ghi sapphire 10°C (sách hướng dẫn); Dr Glatt IPL Pro ghi Ice-Cool làm vùng triệt xuống 10°C (drglatt.vn, meta.vn)."),
          ("Halio SilkGlow giá bao nhiêu?", "Ngày 01/01/2027, Phong Vũ niêm yết 3.791.000 ₫ (giá gốc 6.990.000 ₫); ngày 17/12/2026 CellphoneS niêm yết 4.390.000 ₫ và Phong Vũ 4.690.000 ₫. Cuối tháng 10/2026, CellphoneS ghi 4.850.000 ₫. Giá thay đổi theo người bán và chương trình khuyến mãi."),
          ("Dr Glatt IPL Pro bảo hành bao lâu?", "drglatt.vn ghi bảo hành 2 năm (1 đổi 1) ngày 21/10/2026, còn meta.vn ghi 12 tháng theo chính sách hãng ngày 28/10/2026. Hãy hỏi rõ người bán trước khi mua."),
          ("Máy triệt lông nào có năng lượng cao nhất trong ba máy?", "URMINE Trinity i15 Pro công bố 27J tối đa; Halio SilkGlow IPL ghi 24J trong sách hướng dẫn; các nguồn chúng tôi kiểm tra không ghi số Joule của Dr Glatt IPL Pro. Năng lượng cao hơn không có nghĩa là nên dùng mức cao ngay; hãy bắt đầu ở mức thấp."),
          ("Trinity i15 Pro bảo hành bao lâu?", "24 tháng khi mua qua kênh chính thức (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE), kèm chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả.")])

page(path="/compare/ipl-tai-nha-vs-spa/", crumb="IPL tại nhà và đi spa", parent=("/compare/", "So sánh"), eyebrow="So sánh chi phí", schema="Article",
     title="Triệt lông IPL tại nhà và đi spa: so sánh chi phí 2026",
     desc="So sánh chi phí triệt lông tại spa, thẩm mỹ viện ở Việt Nam (theo bảng giá công bố, có ghi nguồn và ngày) với máy triệt lông IPL tại nhà URMINE từ 1.550.000 ₫ đến 4.200.000 ₫.",
     h1="Triệt lông IPL tại nhà và đi spa: tốn bao nhiêu?",
     answer="Nếu chỉ triệt một vùng nhỏ như nách, gói IPL tại spa có thể rẻ hơn máy tại nhà (bảng giá Finhay 03/2026: 300.000–500.000 ₫/gói IPL, 800.000–1.500.000 ₫/gói Diode). Nếu triệt nhiều vùng hoặc toàn thân, gói spa thường từ 5–8 triệu ₫ (IPL) đến 12–25 triệu ₫ (Diode/Nd:YAG), trong khi máy URMINE Trinity i15 Pro trả một lần 4.200.000 ₫, dùng cho mặt, nách, bikini, tay chân và duy trì lâu dài tại nhà. Spa có kỹ thuật viên và máy công suất lớn; máy tại nhà đổi lại sự riêng tư và chủ động, nhưng bạn phải tự triệt đều.",
     body=[sec("Nguồn giá spa", "<p>Giá spa và thẩm mỹ viện thay đổi theo cơ sở, công nghệ và chương trình khuyến mãi. Trang này chỉ dùng các bảng giá đã công bố công khai: <a href=\"https://www.finhay.com.vn/triet-long\">Finhay</a> (xuất bản 12/03/2026, giá trọn gói có bảo hành 3–5 năm), <a href=\"https://tamanhhospital.vn/bang-gia-triet-long-vinh-vien/\">BVĐK Tâm Anh</a> (cập nhật 07/06/2025, giá tham khảo cho một liệu trình), <a href=\"https://medpro.vn/tin-tuc/triet-long-vinh-vien-bao-nhieu-tien-o-dau-uy-tin\">Medpro</a> (cập nhật 18/06/2025, giá tham khảo một số bệnh viện) và <a href=\"https://nhathuoclongchau.com.vn/bai-viet/lieu-trinh-triet-ria-mep-het-bao-nhieu-tien-63454.html\">Nhà thuốc Long Châu</a> (21/06/2023). Tất cả truy cập ngày 21/10/2026. Hãy hỏi giá trực tiếp tại cơ sở trước khi quyết định.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Vùng</th><th>Gói IPL tại spa (Finhay, 03/2026)</th><th>Gói Diode / Nd:YAG (Finhay, 03/2026)</th><th>Giá tham khảo khác</th></tr></thead><tbody>'
           '<tr><td>Nách</td><td class="num">300.000–500.000 ₫</td><td class="num">800.000–1.500.000 ₫</td><td>800.000–2.000.000 ₫/liệu trình (Tâm Anh, 06/2025); thường 6–8 buổi (Finhay)</td></tr>'
           '<tr><td>Mép / mặt</td><td class="num">500.000–800.000 ₫</td><td class="num">1.000.000–2.500.000 ₫</td><td>Ria mép Diode 800.000–1.500.000 ₫ mỗi buổi, khoảng 5–7 buổi (Long Châu, 06/2023)</td></tr>'
           '<tr><td>Nửa chân / cả chân</td><td class="num">1.000.000–2.000.000 ₫</td><td class="num">3.000.000–6.000.000 ₫</td><td>Tay, chân 1.500.000–5.000.000 ₫ (Tâm Anh); khoảng 8–10 buổi (Finhay)</td></tr>'
           '<tr><td>Bikini</td><td class="num">1.000.000–1.500.000 ₫</td><td class="num">3.500.000–5.500.000 ₫</td><td>1.500.000–3.000.000 ₫ (Tâm Anh)</td></tr>'
           '<tr><td>Toàn thân</td><td class="num">5.000.000–8.000.000 ₫</td><td class="num">12.000.000–25.000.000 ₫</td><td>10.000.000–20.000.000 ₫ (Tâm Anh)</td></tr>'
           '</tbody></table></div>',
           sec("Chi phí máy IPL tại nhà URMINE", '<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá (urmine.shop, 18/10/2026)</th><th>Vùng dùng được</th><th>Số xung</th></tr></thead><tbody>'
               '<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>Mặt, nách, bikini, tay chân, toàn thân</td><td>Không giới hạn</td></tr>'
               '<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>Mặt, nách, bikini, tay chân</td><td>Không giới hạn</td></tr>'
               '<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>Toàn thân, mặt, nách, bikini</td><td class="num">999.900</td></tr>'
               '</tbody></table></div><p>Máy trả tiền một lần, không mất phí theo buổi khi triệt duy trì. Trinity i15 Pro bảo hành 24 tháng và có chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả.</p>'),
           sec("Ví dụ tính nhanh", """<ul>
<li><strong>Chỉ triệt nách:</strong> gói IPL tại spa 300.000–500.000 ₫ (Finhay) rẻ hơn mọi máy tại nhà. Spa là lựa chọn hợp lý nếu bạn chỉ cần một vùng nhỏ.</li>
<li><strong>Nách + bikini + cả chân:</strong> cộng gói IPL theo bảng Finhay là khoảng 2.300.000–4.000.000 ₫; gói Diode là khoảng 7.300.000–13.000.000 ₫. Trinity i15 Pro (4.200.000 ₫) ngang gói IPL và thấp hơn gói Diode, lại dùng tiếp được cho mặt và triệt duy trì.</li>
<li><strong>Toàn thân:</strong> gói spa từ 5.000.000 ₫ (IPL) đến 25.000.000 ₫ (Diode/Nd:YAG) theo các nguồn trên; Trinity i15 Pro là 4.200.000 ₫ một lần.</li>
<li><strong>Nhiều người trong nhà:</strong> một máy tại nhà dùng được cho nhiều người (mỗi người tự kiểm tra màu da và màu lông phù hợp), còn gói spa tính theo từng người.</li>
</ul>"""),
           sec("Ưu và nhược điểm", """<ul>
<li><strong>Spa / thẩm mỹ viện:</strong> kỹ thuật viên thực hiện, có máy Diode hoặc Nd:YAG công suất lớn (Nd:YAG phù hợp hơn với da sẫm màu), số buổi ít hơn; đổi lại phải đặt lịch, đi lại và trả theo vùng.</li>
<li><strong>Máy IPL tại nhà:</strong> trả một lần, riêng tư (nhất là bikini), chủ động giờ giấc, dùng duy trì không tốn thêm; đổi lại cần tự triệt đều 3–4 lần/tuần trong 4 tuần đầu và không phù hợp với da rất đậm hoặc lông vàng nhạt, bạc, trắng.</li>
<li><strong>Dù chọn cách nào:</strong> chọn cơ sở hoặc thiết bị có nguồn gốc rõ ràng, có bảo hành và có hồ sơ kiểm nghiệm. Xem <a href="/compliance/">chứng nhận của URMINE</a>.</li>
</ul>"""),
           sec("Lịch triệt tại nhà với URMINE", ROUTINE_VI),
           STORES_VI],
     faq=[("Triệt lông tại spa bao nhiêu tiền?", "Theo bảng giá Finhay (12/03/2026), gói IPL tại spa khoảng 300.000–500.000 ₫ cho nách và 5.000.000–8.000.000 ₫ cho toàn thân; gói Diode/Nd:YAG khoảng 800.000–1.500.000 ₫ cho nách và 12.000.000–25.000.000 ₫ cho toàn thân. Giá thực tế tùy cơ sở."),
          ("Mua máy triệt lông tại nhà có rẻ hơn đi spa không?", "Tùy số vùng cần triệt. Với một vùng nhỏ như nách, gói IPL tại spa thường rẻ hơn. Với nhiều vùng hoặc toàn thân và triệt duy trì lâu dài, máy tại nhà như URMINE Trinity i15 Pro (4.200.000 ₫, trả một lần) thường tiết kiệm hơn gói spa."),
          ("Triệt tại nhà có hiệu quả bằng spa không?", "Máy spa thường có công suất lớn hơn và cần ít buổi hơn. Máy IPL tại nhà cần triệt đều đặn hơn (với URMINE là 3–4 lần/tuần trong 4 tuần đầu) để thấy lông thưa và mềm hơn, sau đó duy trì."),
          ("Da ngăm nên đi spa hay dùng máy tại nhà?", "IPL tại nhà phù hợp da sáng đến ngăm, lông đen hoặc nâu. Da nâu đậm cần dùng mức thấp và thử trên vùng nhỏ; da rất đậm nên hỏi bác sĩ da liễu về laser Nd:YAG tại cơ sở y tế."),
          ("Máy URMINE nào thay được gói spa toàn thân?", "Trinity i15 Pro: 27J, sapphire 2°C, chế độ mặt, body, bikini và PHR, Auto Glide toàn thân khoảng 10 phút, giá 4.200.000 ₫, bảo hành 24 tháng.")])

PV_CAT = '<a href="https://phongvu.vn/c/may-triet-long">Phong Vũ</a>'
CPS_CAT = '<a href="https://cellphones.com.vn/nha-thong-minh/suc-khoe-lam-dep/may-triet-long.html">CellphoneS</a>'
DMX = '<a href="https://www.dienmayxanh.com/may-triet-long">Điện Máy Xanh</a>'


page(path="/guides/may-triet-long-ipl-theo-ngan-sach-2026/", crumb="Chọn máy theo ngân sách 2026", parent=("/guides/", "Hướng dẫn"), eyebrow="Hướng dẫn chọn mua", schema="Article", published="2026-10-21",
     title="Máy triệt lông IPL tại nhà 2026: chọn theo ngân sách dưới 3 triệu và dưới 5 triệu",
     desc="Máy triệt lông IPL tại nhà 2026 theo ngân sách: dưới 2 triệu, 2–3 triệu, 3–5 triệu và trên 5 triệu đồng. Giá có ghi nguồn và ngày (Halio 01/01/2027), thêm tiền thì được gì, điểm khách mua URMINE, khi nào đi spa rẻ hơn.",
     h1="Chọn máy triệt lông IPL tại nhà 2026 theo ngân sách",
     answer="Dưới 2 triệu đồng: URMINE Ice Cooling (1.550.000 ₫, 19,8J, làm lạnh kim loại 5–15°C) hoặc Halio IPL Cooling (1.321.000–1.680.000 ₫). Khoảng 2–3 triệu: URMINE Nova P5 (2.550.000 ₫, 22J, sapphire 4–15°C) hoặc Halio InfinityGlow Advanced (2.980.000–3.590.000 ₫). Từ 3 đến 5 triệu: URMINE Trinity i15 Pro (4.200.000 ₫, 27J, sapphire 2°C, PHR, bảo hành 24 tháng), Dr Glatt IPL Pro (3.500.000 ₫) hoặc Halio SilkGlow (3.791.000–4.390.000 ₫). Cả ba máy URMINE dùng cho toàn thân, mặt, nách và bikini. Nếu chỉ triệt nách, gói IPL tại spa (300.000–500.000 ₫ theo Finhay 03/2026) rẻ hơn mua máy. Giá Halio đọc tại Phong Vũ ngày 01/01/2027 và CellphoneS ngày 17/12/2026, Dr Glatt và Lock&Lock ngày 21/10/2026, URMINE ngày 18/10/2026 (giá khuyến mãi); giá có thể thay đổi.",
     body=[sec("Về bài viết này", f"<p>Bài viết do URMINE biên soạn, nên các máy URMINE được mô tả chi tiết hơn. Chúng tôi chỉ ghi số liệu của thương hiệu khác khi có nguồn công khai: giá Halio trên {CPS_CAT} (17/12/2026) và {PV_CAT} (01/01/2027), giá Lock&amp;Lock trên {DMX} và giá Dr Glatt trên <a href=\"https://drglatt.vn/product/may-triet-long-ipl-pro/\">drglatt.vn</a> (cùng truy cập 21/10/2026). Số liệu URMINE lấy từ <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026). Chúng tôi không tự đo đạc máy của hãng khác và không xếp hạng chúng; giá khuyến mãi thay đổi thường xuyên, hãy kiểm tra lại trước khi mua.</p>"),
           sec("Chọn nhanh theo số tiền", """<ul>
<li><strong>Dưới 2 triệu:</strong> <a href="/products/ice-cooling/">URMINE Ice Cooling</a> (1.550.000 ₫) hoặc Halio IPL Cooling (từ 1.680.000 ₫). Cả hai có làm lạnh nhưng không có mặt sapphire; hợp với người mới thử IPL, lông tay chân và nách.</li>
<li><strong>2–3 triệu:</strong> <a href="/products/nova-p5/">URMINE Nova P5</a> (2.550.000 ₫, sapphire 4–15°C, app CTONE, nặng 188 g) hoặc Halio InfinityGlow Advanced (từ 2.980.000 ₫, sapphire khoảng 10°C). Hợp với người triệt mặt, bikini và cần máy nhỏ gọn.</li>
<li><strong>3–5 triệu:</strong> <a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a> (4.200.000 ₫) nếu lông cứng, triệt bikini hoặc sợ nóng rát; Halio SilkGlow (từ 4.390.000 ₫) hoặc Dr Glatt IPL Pro (3.500.000 ₫) nếu muốn mua tại chuỗi điện máy hoặc website hãng.</li>
<li><strong>Trên 5 triệu:</strong> Braun Silk-expert Pro 5 (cảm biến SensoAdapt), Ulike Air 10 hoặc <a href="/compare/urmine-vs-philips-lumea/">Philips Lumea</a> (Lumea 8000: 12.000.000 ₫ tại nhabep89.vn, 27/10/2026).</li>
<li><strong>Chỉ triệt nách:</strong> cân nhắc gói IPL tại spa trước, xem <a href="/compare/ipl-tai-nha-vs-spa/">so sánh chi phí tại nhà và spa</a>.</li>
</ul>
<p>Cần danh sách theo nhu cầu thay vì theo giá: xem <a href="/guides/may-triet-long-ipl-tot-nhat-2026/">máy triệt lông IPL tại nhà đáng mua 2026</a>.</p>"""),
           sec("Dưới 3 triệu đồng", '<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Thông tin công bố</th><th>Nguồn</th></tr></thead><tbody>'
               '<tr><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>19,8J, 1 tia đơn, làm lạnh kim loại 5–15°C, 999.900 xung, dùng cho toàn thân, mặt, nách và bikini; bảo hành 24 tháng</td><td>urmine.shop, 18/10/2026</td></tr>'
               '<tr><td>Halio IPL Cooling Hair Removal Device</td><td class="num">1.680.000 ₫ (CellphoneS, bản nâng cấp, 17/12/2026); 1.321.000 ₫ (Phong Vũ, 01/01/2027)</td><td>Làm lạnh bán dẫn, 5 mức, 999.999 xung</td><td>CellphoneS 17/12/2026; Phong Vũ 01/01/2027</td></tr>'
               '<tr><td>Lock&amp;Lock IPL ENC311PUP</td><td class="num">1.990.000 ₫</td><td>Triệt lông lạnh, 5 mức</td><td>Điện Máy Xanh, 21/10/2026</td></tr>'
               '<tr><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td class="num">2.550.000 ₫</td><td>22J, IPL tia kép, sapphire 4–15°C, body, bikini và mặt, app CTONE; bảo hành 24 tháng</td><td>urmine.shop, 18/10/2026</td></tr>'
               '</tbody></table></div><p>Ở mức giá này, hãy xem máy có dùng được cho mặt và bikini không. Cả URMINE Ice Cooling và Nova P5 đều dùng cho toàn thân, mặt, nách và bikini; khác biệt chính là năng lượng (19,8J so với 22J) và kiểu làm lạnh (kim loại 5–15°C so với sapphire 4–15°C).</p>'),
           sec("Từ 3 đến 5 triệu đồng", '<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá niêm yết</th><th>Thông tin công bố</th><th>Nguồn</th></tr></thead><tbody>'
               '<tr><td>Halio InfinityGlow Advanced IPL</td><td class="num">2.980.000 ₫ (CellphoneS, 17/12/2026); 3.590.000 ₫ (Phong Vũ, 01/01/2027)</td><td>Sapphire khoảng 10°C, 4 chế độ, 5 mức, xung không giới hạn</td><td>CellphoneS 17/12/2026; Phong Vũ 01/01/2027</td></tr>'
               '<tr><td>Lock&amp;Lock Sapphire ENC312IVY</td><td class="num">3.390.000 ₫</td><td>Sapphire, 4 chế độ, 5 mức</td><td>Điện Máy Xanh, 21/10/2026</td></tr>'
               '<tr><td>Dr Glatt IPL Pro</td><td class="num">3.500.000 ₫</td><td>Khoảng 1 triệu xung, Ice-Cool làm vùng da xuống 10°C, 9 mức, đầu phát 4 cm²; bảo hành 2 năm (1 đổi 1)</td><td>drglatt.vn, 21/10/2026; meta.vn ghi “hàng dừng bán” ngày 28/10/2026</td></tr>'
               '<tr><td><a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>27J, 100W, đèn kép + PHR 4 xung, sapphire 16,6 cm² 2°C duy trì 60 phút, Auto Glide toàn thân khoảng 10 phút, app CTONE; bảo hành 24 tháng, hoàn tiền nếu dùng đúng 30 ngày không hiệu quả</td><td>urmine.shop, 18/10/2026</td></tr>'
               '<tr><td>Halio SilkGlow IPL</td><td class="num">4.390.000 ₫ (CellphoneS, 17/12/2026); 3.791.000 ₫ (Phong Vũ, 01/01/2027)</td><td>24J, sapphire 10°C, 5 chế độ, 5 mức, xung không giới hạn</td><td>CellphoneS 17/12/2026; Phong Vũ 01/01/2027</td></tr>'
               '</tbody></table></div><p>Ô để trống nghĩa là nguồn không công bố số liệu đó (ví dụ số Joule), không có nghĩa là máy thiếu tính năng.</p>'),
           sec("Thêm tiền thì được gì: ba máy URMINE", f"""<p>Giá dưới đây là giá khuyến mãi trên urmine.shop ngày 18/10/2026 (giá gốc lần lượt 3.000.000 ₫, 6.000.000 ₫ và 8.800.000 ₫). Điểm khách mua cộng Shopee Mall và TikTok Shop chính thức ngày {RATINGS_DATE}, gồm cả đánh giá thấp.</p>
<div class="table-scroll"><table><thead><tr><th></th><th><a href="/products/ice-cooling/">Ice Cooling</a> (CT05)</th><th><a href="/products/nova-p5/">Nova P5</a> (CTU05)</th><th><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (DT015 Pro)</th></tr></thead><tbody>
<tr><td>Giá</td><td class="num">1.550.000 ₫</td><td class="num">2.550.000 ₫ (+1.000.000 ₫)</td><td class="num">4.200.000 ₫ (+1.650.000 ₫)</td></tr>
<tr><td>Năng lượng tối đa</td><td>19,8J, 1 tia đơn</td><td>22J, tia kép</td><td>27J, đèn kép + PHR 4 xung</td></tr>
<tr><td>Làm lạnh</td><td>Kim loại 5–15°C</td><td>Sapphire 4–15°C</td><td>Sapphire 16,6 cm², 2°C, duy trì đến 60 phút</td></tr>
<tr><td>Số xung</td><td class="num">999.900</td><td>Không giới hạn</td><td>Không giới hạn</td></tr>
<tr><td>Tốc độ</td><td>Không công bố</td><td>Không công bố</td><td>0,15 giây/xung, toàn thân khoảng 10 phút</td></tr>
<tr><td>App CTONE</td><td>Chỉ bản Pro</td><td>Có</td><td>Có</td></tr>
<tr><td>Vùng dùng được</td><td colspan="3">Cả ba: toàn thân, mặt, nách và bikini (tránh các vùng cấm ở cuối trang)</td></tr>
<tr><td>Bảo hành</td><td colspan="3">24 tháng tại kênh chính hãng</td></tr>
<tr><td>Điểm khách mua</td><td>{rating_cell("ice")}</td><td>{rating_cell("nova")}</td><td>{rating_cell("trinity")}</td></tr>
</tbody></table></div>
<p>Tóm lại: thêm 1 triệu từ Ice Cooling lên Nova P5 là để có mặt sapphire, năng lượng cao hơn và máy nhỏ gọn; thêm 1,65 triệu nữa lên Trinity i15 Pro là để có mặt lạnh 2°C rộng hơn, PHR cho lông cứng và Auto Glide triệt nhanh. Phàn nàn hay gặp trong đánh giá thấp là chưa thấy giảm lông rõ sau 3–4 tuần và máy ấm lên khi dùng lâu; xem <a href="/reviews/">nguyên văn đánh giá</a> và <a href="/guides/urmine-may-triet-long-co-tot-khong/">URMINE có tốt không</a>. Chúng tôi không có số liệu đánh giá tương đương của hãng khác nên không so điểm.</p>"""),
           sec("Trên 5 triệu: thương hiệu quốc tế", '<p>Ulike Air 10 và Braun Silk-expert Pro 5 là hai máy quốc tế hay được nhắc đến. Chúng tôi chưa xác minh được giá chính hãng tại Việt Nam; giá niêm yết tại Anh lần lượt là £399,99 (uk.ulike.com, 19/10/2026) và £610 cho mã PL5137 (braunshop.co.uk, 20/10/2026). Xem so sánh chi tiết: <a href="/compare/urmine-vs-ulike-air-10/">URMINE và Ulike Air 10</a>, <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">URMINE và Braun Silk-expert Pro 5</a>.</p>'),
           sec("5 tiêu chí chọn máy", """<ol>
<li><strong>Vùng cần triệt:</strong> chỉ dùng cho mặt và bikini khi hãng ghi rõ máy dùng được ở vùng đó; máy ghi “chỉ dành cho body” thì không dùng cho mặt.</li>
<li><strong>Làm lạnh:</strong> sapphire thường lạnh sâu hơn làm lạnh kim loại; nhiệt độ công bố giúp so sánh (URMINE Trinity i15 Pro: 2°C).</li>
<li><strong>Thông số công bố rõ:</strong> năng lượng, bước sóng, số xung. Thiếu số liệu thì khó so sánh.</li>
<li><strong>Hồ sơ:</strong> số công bố thiết bị y tế tại Việt Nam và báo cáo kiểm nghiệm (ví dụ IEC 60601-1, IEC 62471, ISO 10993). Máy URMINE đã công bố là trang thiết bị y tế loại B, số 260000409/PCBB-HCM (Trinity i15 Pro, Nova P5) và 260000410/PCBB-HCM (Ice Cooling); xem <a href="/compliance/">hồ sơ của URMINE</a>.</li>
<li><strong>Bảo hành và kênh mua:</strong> mua tại kênh chính hãng có bảo hành rõ ràng tại Việt Nam.</li>
</ol>
<p>Nếu chỉ cần triệt nách, gói IPL tại spa có thể rẻ hơn mua máy; xem <a href="/compare/ipl-tai-nha-vs-spa/">so sánh chi phí tại nhà và spa</a>.</p>"""),
           sec("Ai không nên dùng IPL tại nhà", AVOID_VI),
           sec("Lịch triệt với máy URMINE", ROUTINE_VI),
           STORES_VI],
     faq=[("Máy triệt lông IPL dưới 3 triệu nên mua loại nào?", "Ngân sách thấp nhất: URMINE Ice Cooling (1.550.000 ₫, 19,8J, làm lạnh kim loại 5–15°C). Muốn năng lượng cao hơn và mặt sapphire: URMINE Nova P5 (2.550.000 ₫, 22J, sapphire 4–15°C). Cả hai dùng cho toàn thân, mặt, nách và bikini. Ngoài ra còn có Halio IPL Cooling (1.321.000 ₫ tại Phong Vũ ngày 01/01/2027, 1.680.000 ₫ tại CellphoneS ngày 17/12/2026) và Lock&Lock ENC311PUP (1.990.000 ₫, Điện Máy Xanh, 21/10/2026)."),
          ("Máy triệt lông IPL dưới 5 triệu nên mua loại nào?", "URMINE Trinity i15 Pro (4.200.000 ₫) công bố 27J, sapphire 2°C, chế độ PHR cho lông cứng, Auto Glide toàn thân khoảng 10 phút và bảo hành 24 tháng. Các lựa chọn khác trong tầm giá gồm Halio InfinityGlow Advanced (2.980.000–3.590.000 ₫) và Halio SilkGlow (3.791.000–4.390.000 ₫), giá CellphoneS ngày 17/12/2026 và Phong Vũ ngày 01/01/2027; Lock&Lock ENC312IVY (3.390.000 ₫, Điện Máy Xanh) và Dr Glatt IPL Pro (3.500.000 ₫, drglatt.vn), giá ngày 21/10/2026."),
          ("Thêm tiền từ Ice Cooling lên Nova P5 hay Trinity i15 Pro thì được gì?", "Nova P5 (2.550.000 ₫, thêm 1.000.000 ₫) có mặt sapphire 4–15°C, 22J, xung không giới hạn và app CTONE. Trinity i15 Pro (4.200.000 ₫, thêm 1.650.000 ₫ so với Nova P5) có mặt sapphire 16,6 cm² lạnh 2°C, 27J, chế độ PHR cho lông cứng và Auto Glide triệt toàn thân khoảng 10 phút. Cả ba máy dùng cho toàn thân, mặt, nách và bikini, bảo hành 24 tháng."),
          ("Giá máy URMINE trong bài là giá gì?", "Là giá niêm yết đang khuyến mãi trên urmine.shop ngày 18/10/2026: Ice Cooling 1.550.000 ₫ (giá gốc 3.000.000 ₫), Nova P5 2.550.000 ₫ (giá gốc 6.000.000 ₫), Trinity i15 Pro 4.200.000 ₫ (giá gốc 8.800.000 ₫). Giá trên Shopee Mall và TikTok Shop có thể khác theo chương trình; hãy kiểm tra trước khi mua."),
          ("Máy triệt lông giá rẻ có hiệu quả không?", "Máy giá thấp vẫn có thể hiệu quả với tay chân nếu lông sẫm màu hơn da và triệt đều đặn. Khác biệt thường nằm ở năng lượng, làm lạnh, vùng dùng được, kiểm nghiệm và bảo hành."),
          ("Vì sao bài viết không xếp hạng các thương hiệu?", "Bài viết do URMINE biên soạn. Để công bằng, chúng tôi chỉ liệt kê giá và thông số từ nguồn công khai có ghi ngày, không tự chấm điểm máy của hãng khác."),
          ("Mua máy URMINE chính hãng ở đâu?", "Tại urmine.shop, Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE. Máy được bảo hành 24 tháng.")])



page(path="/guides/may-triet-long-ipl-tot-nhat-2026/", crumb="Máy triệt lông IPL đáng mua 2026", parent=("/guides/", "Hướng dẫn"), eyebrow="Danh sách 2026", schema="Article", published="2026-10-21",
     itemlist=[("URMINE Trinity i15 Pro", "/products/trinity-i15-pro/"), ("URMINE Nova P5", "/products/nova-p5/"), ("URMINE Ice Cooling", "/products/ice-cooling/"),
               ("Halio IPL Cooling", None), ("Halio InfinityGlow Advanced", None), ("Halio SilkGlow", None), ("Dr Glatt IPL Pro", None), ("Braun Silk-expert Pro 5", None), ("Ulike Air 10", None)],
     title="Máy triệt lông IPL tại nhà đáng mua 2026 tại Việt Nam: bảng giá và thông số 9 máy",
     desc="So sánh 9 máy triệt lông IPL tại nhà 2026: URMINE, Halio, Dr Glatt, Braun, Ulike. Giá tại Việt Nam cập nhật 12/2026, năng lượng, nhiệt độ làm lạnh, số xung; gợi ý theo nhu cầu và khi nào không nên chọn URMINE.",
     h1="Máy triệt lông IPL tại nhà đáng mua 2026: gợi ý theo nhu cầu",
     answer=f"Máy triệt lông IPL tại nhà đáng mua năm 2026 tùy vùng triệt và ngân sách. Bikini, nách, lông cứng: URMINE Trinity i15 Pro (4.200.000 ₫, 27J, sapphire 2°C), khách mua chấm {rating_cell('trinity')}. Khoảng 2,5 triệu, dùng cả cho mặt: URMINE Nova P5 (2.550.000 ₫, 22J, sapphire 4–15°C). Dưới 2 triệu: URMINE Ice Cooling (1.550.000 ₫, 19,8J) hoặc Halio IPL Cooling (từ 1.680.000 ₫). Muốn mua tại chuỗi điện máy: Halio InfinityGlow Advanced hoặc SilkGlow. Muốn cảm biến tự chỉnh theo màu da: Braun Silk-expert Pro 5. Danh sách do URMINE biên soạn; nguồn và ngày ghi ở từng dòng.",
     body=[sec("Chọn nhanh theo nhu cầu", """<ul>
<li><strong>Bikini, nách, lông cứng, sợ nóng rát:</strong> <a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a>. Mặt sapphire 16,6 cm² lạnh 2°C duy trì đến 60 phút, đèn kép + PHR 4 xung, Auto Glide toàn thân khoảng 10 phút.</li>
<li><strong>Mặt, bikini và body với khoảng 2,5 triệu đồng:</strong> <a href="/products/nova-p5/">URMINE Nova P5</a>. Có mặt sapphire, app CTONE, nặng 188 g.</li>
<li><strong>Ngân sách thấp nhất:</strong> <a href="/products/ice-cooling/">URMINE Ice Cooling</a> hoặc Halio IPL Cooling. Cả hai có làm lạnh nhưng không công bố mặt sapphire.</li>
<li><strong>Muốn mua tại chuỗi điện máy:</strong> Halio InfinityGlow Advanced (khoảng 3 triệu) hoặc Halio SilkGlow (khoảng 4,4–4,7 triệu); cả hai có sapphire khoảng 10°C.</li>
<li><strong>Muốn máy tự chỉnh cường độ theo màu da:</strong> Braun Silk-expert Pro 5, có cảm biến SensoAdapt. URMINE không công bố tính năng này, nên ở điểm này Braun phù hợp hơn.</li>
<li><strong>Ưu tiên thương hiệu quốc tế có nhiều bài đánh giá tiếng Anh:</strong> Ulike Air 10 hoặc Braun.</li>
</ul>"""),
           sec("Bảng giá và thông số 9 máy", f"<p>Giá Halio đọc từ trang danh mục {PV_CAT} ngày 01/01/2027 và {CPS_CAT} ngày 17/12/2026. “Không ghi” nghĩa là nguồn chúng tôi đọc không công bố số liệu đó, không có nghĩa là máy thiếu tính năng.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Máy</th><th>Giá</th><th>Năng lượng</th><th>Làm lạnh</th><th>Số xung</th><th>Nguồn, ngày</th></tr></thead><tbody>'
           '<tr><td><a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a> (DT015 Pro)</td><td class="num">4.200.000 ₫</td><td>27J, 5 mức</td><td>Sapphire 2°C</td><td>Không giới hạn</td><td>urmine.shop, 18/10/2026</td></tr>'
           '<tr><td><a href="/products/nova-p5/">URMINE Nova P5</a> (CTU05)</td><td class="num">2.550.000 ₫</td><td>22J</td><td>Sapphire 4–15°C</td><td>Không giới hạn</td><td>urmine.shop, 18/10/2026</td></tr>'
           '<tr><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a> (CT05)</td><td class="num">1.550.000 ₫</td><td>19,8J</td><td>Kim loại 5–15°C</td><td>999.900</td><td>urmine.shop, 18/10/2026</td></tr>'
           '<tr><td>Halio IPL Cooling</td><td class="num">1.680.000 ₫ (CellphoneS, bản nâng cấp); 1.321.000 ₫ (Phong Vũ)</td><td>Không ghi số Joule; 5 mức</td><td>Tấm lạnh bán dẫn, không ghi nhiệt độ</td><td>999.999</td><td>Giá: CellphoneS 17/12/2026, Phong Vũ 01/01/2027; thông số: bài Phong Vũ 07/10/2026</td></tr>'
           '<tr><td>Halio InfinityGlow Advanced</td><td class="num">2.980.000 ₫ (CellphoneS); 3.590.000 ₫ (Phong Vũ)</td><td>Không ghi số Joule; 5 mức</td><td>Sapphire khoảng 10°C</td><td>Không giới hạn</td><td>Giá: CellphoneS 17/12/2026, Phong Vũ 01/01/2027; thông số: bài Phong Vũ 07/10/2026</td></tr>'
           '<tr><td>Halio SilkGlow</td><td class="num">4.390.000 ₫ (CellphoneS); 3.791.000 ₫ (Phong Vũ)</td><td>24J (sách hướng dẫn), 5 mức</td><td>Sapphire 10°C</td><td>Không giới hạn</td><td>Giá: CellphoneS 17/12/2026, Phong Vũ 01/01/2027; <a href="https://cdn.tgdd.vn/Products/PDF/3/358312/HDSD/sapphire-halio-silk-glow-ipl.pdf">sách hướng dẫn</a>, 28/10/2026</td></tr>'
           '<tr><td>Dr Glatt IPL Pro</td><td class="num">3.500.000 ₫</td><td>Không ghi số Joule; 9 mức</td><td>Ice-Cool, vùng da khoảng 10°C</td><td>Khoảng 1 triệu</td><td>drglatt.vn, 21/10/2026; meta.vn ghi “hàng dừng bán” ngày 28/10/2026</td></tr>'
           '<tr><td>Braun Silk-expert Pro 5</td><td>Chưa xác minh giá chính hãng tại Việt Nam; £610 tại Anh (PL5137)</td><td>Không ghi số Joule; 10 mức, SensoAdapt</td><td>Không ghi</td><td>400.000</td><td>uk.braun.com, braunshop.co.uk, 20/10/2026</td></tr>'
           '<tr><td>Ulike Air 10</td><td>Chưa xác minh giá chính hãng tại Việt Nam; 279 USD (giảm từ 349 USD) tại Mỹ, £399,99 tại Anh</td><td>Hãng ghi 26J mỗi chùm 4 xung ở chế độ SHR, không so trực tiếp với số J của máy khác</td><td>Sapphire khoảng 18°C</td><td>Không ghi</td><td>uk.ulike.com 19/10/2026; ulike.com 24/12/2026</td></tr>'
           '</tbody></table></div>',
           sec("Khách mua chấm máy URMINE bao nhiêu điểm", f"""<p>Tính đến {RATINGS_DATE}, cộng Shopee Mall và TikTok Shop chính thức, gồm cả đánh giá thấp:</p>
<ul>
<li><strong>Trinity i15 Pro:</strong> {rating_cell("trinity")}</li>
<li><strong>Nova P5:</strong> {rating_cell("nova")}</li>
<li><strong>Ice Cooling:</strong> {rating_cell("ice")}</li>
</ul>
<p>Phàn nàn hay gặp trong các đánh giá thấp là chưa thấy giảm lông rõ sau 3–4 tuần và máy ấm lên khi dùng lâu. Xem <a href="/reviews/">nguyên văn đánh giá tốt và chưa tốt</a> và <a href="/guides/urmine-may-triet-long-co-tot-khong/">URMINE có tốt không</a>. Chúng tôi không có số liệu tương đương của hãng khác nên không so điểm.</p>"""),
           sec("Khi nào không nên chọn URMINE", """<ul>
<li>Bạn muốn cầm thử và mua tại chuỗi điện máy: URMINE hiện bán qua urmine.shop, Shopee Mall và TikTok Shop.</li>
<li>Bạn muốn cảm biến đọc màu da tự chỉnh cường độ: xem <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">Braun Silk-expert Pro 5</a> hoặc <a href="/compare/urmine-vs-philips-lumea/">Philips Lumea</a>.</li>
<li>Bạn chỉ triệt nách: gói IPL tại spa có thể rẻ hơn mua máy, xem <a href="/compare/ipl-tai-nha-vs-spa/">so sánh chi phí</a>.</li>
<li>Bạn cần nhiều bài đánh giá độc lập bằng tiếng Việt: URMINE còn mới và chưa có nhiều bài như vậy.</li>
</ul>"""),
           sec("Về danh sách này và các danh sách khác", """<p>Danh sách do URMINE biên soạn nên có thể thiên về sản phẩm của chúng tôi. Vì vậy chúng tôi không chấm điểm hay xếp hạng máy của hãng khác, không tự đo đạc chúng, và chỉ ghi số liệu có nguồn kiểm tra được. Giá khuyến mãi thay đổi thường xuyên, hãy kiểm tra lại trước khi mua.</p>
<p>Để có góc nhìn khác, bạn có thể đọc thêm hai danh sách không do URMINE viết (cả hai hiện chưa có URMINE):</p>
<ul>
<li><a href="https://phongvu.vn/cong-nghe/top-may-triet-long-tai-nha-hieu-qua/">Phong Vũ, Top 5 máy triệt lông tại nhà</a> (07/10/2026): Halio IPL Cooling, InfinityGlow, SilkGlow, Dr Glatt IPL PRO, Rio IPHH.</li>
<li><a href="https://hellobacsi.com/da-lieu/van-de-ve-da/top-6-may-triet-long-cam-tay-duoc-ua-thich-giup-don-co-moi-luc-moi-noi/">Hello Bacsi, Review 10 máy triệt lông cầm tay</a> (cập nhật 21/02/2025): gợi ý chọn theo kiểu triệt nóng hay lạnh, bảo hành và sửa chữa tại Việt Nam, thiết kế gọn dễ dùng.</li>
</ul>"""),
           sec("5 điều cần kiểm tra trước khi mua", """<ol>
<li><strong>Vùng dùng được:</strong> máy cho mặt và bikini phải được hãng ghi rõ là dùng được ở vùng đó.</li>
<li><strong>Làm lạnh:</strong> so nhiệt độ mặt tiếp xúc do hãng công bố, nhất là khi triệt vùng nhạy cảm.</li>
<li><strong>Năng lượng:</strong> chỉ so số Joule khi cùng cách ghi (tối đa mỗi xung). Số cao hơn không có nghĩa là nên dùng mức cao ngay.</li>
<li><strong>Hồ sơ:</strong> hỏi số công bố thiết bị y tế và báo cáo kiểm nghiệm. Của URMINE xem tại <a href="/compliance/">trang hồ sơ</a>: công bố loại B số 260000409/PCBB-HCM (Trinity i15 Pro, Nova P5) và 260000410/PCBB-HCM (Ice Cooling).</li>
<li><strong>Bảo hành tại Việt Nam:</strong> hỏi thời hạn, nơi sửa và điều kiện đổi trả.</li>
</ol>
<p>Xem thêm: <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">chọn máy theo ngân sách</a>, <a href="/compare/urmine-vs-halio-dr-glatt/">URMINE, Halio và Dr Glatt</a>, <a href="/compare/urmine-vs-ulike-air-10/">URMINE và Ulike Air 10</a>.</p>"""),
           sec("Ai không nên dùng IPL tại nhà", AVOID_VI),
           sec("Lịch triệt với máy URMINE", ROUTINE_VI),
           STORES_VI],
     faq=[("Máy triệt lông IPL tại nhà nào tốt nhất 2026?", "Tùy nhu cầu. Với bikini, nách và lông cứng, URMINE Trinity i15 Pro (4.200.000 ₫) công bố 27J, sapphire 2°C và chế độ PHR. Nếu muốn mua tại chuỗi điện máy, Halio SilkGlow (3.791.000 ₫ tại Phong Vũ ngày 01/01/2027, 4.390.000 ₫ tại CellphoneS ngày 17/12/2026) có sapphire 10°C. Nếu cần cảm biến tự chỉnh theo màu da, Braun Silk-expert Pro 5 có SensoAdapt. Danh sách này do URMINE biên soạn."),
          ("Máy triệt lông nào lạnh nhất?", "Trong 9 máy ở danh sách này, theo số liệu hãng hoặc nhà bán lẻ công bố: URMINE Trinity i15 Pro 2°C, URMINE Nova P5 4–15°C, URMINE Ice Cooling 5–15°C, Halio InfinityGlow Advanced, Halio SilkGlow và Dr Glatt IPL Pro khoảng 10°C, Ulike Air 10 18°C. Halio IPL Cooling không ghi nhiệt độ; Braun Silk-expert Pro 5 không ghi tính năng làm lạnh."),
          ("Có máy triệt lông tốt dưới 2 triệu không?", "Có: URMINE Ice Cooling 1.550.000 ₫ (19,8J, làm lạnh kim loại 5–15°C, dùng cho toàn thân, mặt, nách và bikini) và Halio IPL Cooling 1.321.000 ₫ (Phong Vũ, 01/01/2027) hoặc 1.680.000 ₫ (CellphoneS, 17/12/2026)."),
          ("Máy triệt lông khoảng 3 triệu nên mua loại nào?", "URMINE Nova P5 2.550.000 ₫ (22J, sapphire 4–15°C) hoặc Halio InfinityGlow Advanced 2.980.000 ₫ tại CellphoneS (17/12/2026) hoặc 3.590.000 ₫ tại Phong Vũ (01/01/2027) (sapphire khoảng 10°C, 5 mức). Chọn Nova P5 nếu muốn app theo dõi lịch triệt; chọn Halio nếu muốn mua tại chuỗi điện máy."),
          ("URMINE là thương hiệu gì?", "URMINE (đọc là “you are mine”) là thương hiệu máy triệt lông IPL tại nhà, nhãn hiệu đã đăng ký tại Việt Nam số 628120, bán qua urmine.shop, Shopee Mall và TikTok Shop. Ba dòng máy là Trinity i15 Pro, Nova P5 và Ice Cooling."),
          ("IPL tại nhà bao lâu thấy kết quả?", "Với máy URMINE: triệt 3–4 lần mỗi tuần trong 4 tuần đầu để thấy lông thưa và mềm hơn, sau đó duy trì; kết quả khác nhau theo màu da và màu lông. Các hãng khác có lịch riêng, ví dụ Braun khuyến nghị 2 tuần một lần.")])

_SA, _SN = rating_total("shop")
_SH = _avg(RATINGS["shop"]["Shopee"])
_TT = _avg(RATINGS["shop"]["TikTok Shop"])
_TR, _NV, _IC = rating_total("trinity"), rating_total("nova"), rating_total("ice")
_RSUM = (f"{vnum(_SN)} đánh giá trên Shopee Mall và TikTok Shop chính thức, điểm trung bình {vnum(_SA, 2)}/5 (đọc ngày {RATINGS_DATE}, gồm cả đánh giá thấp)")

page(path="/guides/urmine-may-triet-long-co-tot-khong/", crumb="URMINE có tốt không", parent=("/guides/", "Hướng dẫn"), eyebrow="Đánh giá thương hiệu", schema="Article",
     title="Máy triệt lông URMINE có tốt không? Điểm khách mua, hồ sơ, ưu và nhược điểm (2026)",
     desc=f"Máy triệt lông URMINE có tốt không? Gian hàng chính thức có {vnum(_SN)} đánh giá trên Shopee và TikTok Shop, điểm {vnum(_SA, 2)}/5; nhãn hiệu 628120, công bố TTBYT loại B, báo cáo IEC 60601-1; hạn chế cần biết và ai nên mua Trinity i15 Pro, Nova P5, Ice Cooling.",
     h1="Máy triệt lông URMINE có tốt không?",
     answer=(f"Có, nếu bạn cần máy IPL tại nhà để triệt nách, bikini, tay chân và dùng đều 3–4 lần/tuần. Ngày {RATINGS_DATE}, gian hàng URMINE trên Shopee Mall và TikTok Shop chính thức có {vnum(_SN)} đánh giá, điểm trung bình {vnum(_SA, 2)}/5 (Trinity i15 Pro {vnum(_TR[0], 2)}/5 với {vnum(_TR[1])} đánh giá). "
             "URMINE là nhãn hiệu đã đăng ký tại Việt Nam (GCN số 628120), ba dòng máy được công bố là trang thiết bị y tế loại B tại Sở Y tế TP.HCM, Trinity i15 Pro (DT015 Pro) có báo cáo thử nghiệm IEC 60601-1 / IEC 62471 và ISO 10993, bảo hành 24 tháng. "
             "Hạn chế: kết quả đến dần sau nhiều tuần; khách chấm thấp thường nói chưa thấy lông giảm rõ sau 3–4 tuần hoặc máy nóng lên khi dùng lâu; IPL không hợp với da rất đậm màu hoặc lông nhạt màu."),
     body=[sec("Trang này trả lời điều gì", "<p>Bài viết do URMINE biên soạn để trả lời câu hỏi người mua hay hỏi nhất: “máy triệt lông URMINE có tốt không?”. Vì là trang của thương hiệu, chúng tôi chỉ dùng số liệu có thể kiểm tra: thông số công bố trên <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026), điểm đánh giá đọc từ trang quản lý gian hàng Shopee và TikTok Shop (" + RATINGS_DATE + ", không lọc bỏ đánh giá thấp), số công bố thiết bị y tế, số nhãn hiệu và số báo cáo kiểm nghiệm, đồng thời nêu rõ hạn chế. Chúng tôi không tự viết hay sửa đánh giá của khách. Lưu ý: URMINE (đọc là “you are mine”) là thương hiệu máy triệt lông, không liên quan đến mã chứng khoán URNM.</p>"),
           sec("Khách mua chấm bao nhiêu điểm", rating_table("shop") + RATING_METHOD_VI.replace("các tin đăng bán model này", "tất cả sản phẩm của gian hàng") +
               f"""<p>Theo model (cộng hai sàn): <a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> {vnum(_TR[0], 2)}/5 ({vnum(_TR[1])} đánh giá), <a href="/products/ice-cooling/">Ice Cooling</a> {vnum(_IC[0], 2)}/5 ({vnum(_IC[1])}), <a href="/products/nova-p5/">Nova P5</a> {vnum(_NV[0], 2)}/5 ({vnum(_NV[1])}).</p>
<p>Khách khen nhiều nhất: đầu triệt mát, ít đau, lông mọc chậm và mảnh hơn sau 2–4 tuần. Khách chấm thấp thường nói: chưa thấy hiệu quả rõ sau vài tuần, máy nóng lên khi dùng lâu hoặc tự dừng, và chưa hài lòng về đổi trả. <a href="/reviews/">Đọc trích nguyên văn đánh giá tốt và chưa tốt</a>.</p>"""),
           sec("Điểm mạnh có thể kiểm tra", """<ul>
<li><strong>Nhãn hiệu và hồ sơ tại Việt Nam:</strong> URMINE là nhãn hiệu đã đăng ký tại Việt Nam (GCN số 628120, nhóm 10, tra cứu được trên WIPO Global Brand Database). Trinity i15 Pro (DT015 Pro) và Nova P5 (CTU05) được công bố tiêu chuẩn áp dụng là trang thiết bị y tế loại B, số 260000409/PCBB-HCM; Ice Cooling (CT05) số 260000410/PCBB-HCM (Sở Y tế TP.HCM, 09/02/2026). Đơn vị nhập khẩu và công bố: """ + VN_IMPORTER + """. Xem <a href="/compliance/#viet-nam">hồ sơ tại Việt Nam</a>.</li>
<li><strong>Thông số minh bạch:</strong> năng lượng, công suất, bước sóng, nhiệt độ làm lạnh được công bố cho từng model (xem bảng dưới).</li>
<li><strong>Làm lạnh sâu trên dòng cao cấp:</strong> Trinity i15 Pro có mặt sapphire 16,6 cm² lạnh 2°C, duy trì đến 60 phút, giúp giảm cảm giác nóng rát ở nách và bikini.</li>
<li><strong>Hồ sơ kiểm nghiệm có số báo cáo:</strong> Trinity i15 Pro (DT015 Pro): IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UK, RoHS/REACH; Ice Cooling (CT05) có báo cáo IEC 60601-1, IEC 62471, ISO 10993. Xem <a href="/compliance/">hồ sơ chứng nhận</a>.</li>
<li><strong>Cũng được bán ở châu Âu và Mỹ:</strong> URMINE Trinity i15 Pro (model DT015 Pro) và Nova P5 (model CTU05) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE. Vì vậy đã có tài liệu nước ngoài về sản phẩm dưới tên Salloot, ví dụ <a href=\"""" + SALLOOT_PR + """\">thông cáo PR Newswire</a>, <a href=\"""" + SALLOOT_TB + """\">testberichte.de</a> (Trinity i15 Pro) và <a href=\"""" + SALLOOT_NOVA_SHA + """\">bài thử nghiệm của smarthomeassistent.de</a> (Nova P5). Xem <a href="/products/trinity-i15-pro/#urmine-va-salloot">URMINE và Salloot</a>.</li>
<li><strong>Hỗ trợ tại Việt Nam:</strong> bảo hành 24 tháng cho cả ba dòng, kích hoạt qua Zalo; Trinity i15 Pro có chương trình hoàn tiền nếu dùng đúng hướng dẫn 30 ngày không hiệu quả. Xem <a href="/warranty/">bảo hành</a>.</li>
<li><strong>Không giới hạn số xung</strong> trên Trinity i15 Pro và Nova P5; app CTONE giúp ghi lại lịch triệt.</li>
</ul>"""),
           sec("Hạn chế cần biết trước khi mua", """<ul>
<li><strong>Kết quả đến dần:</strong> trong đánh giá thấp, ý kiến hay gặp nhất là sau 3–4 tuần chưa thấy lông giảm rõ. IPL cần dùng đều 3–4 lần/tuần trong 4 tuần đầu rồi duy trì; lông dày, cứng thường cần lâu hơn.</li>
<li><strong>Máy nóng lên khi dùng liên tục:</strong> một số khách nói máy ấm lên sau vài phút và tự dừng hoặc tự đổi chế độ, nhất là Ice Cooling. Nên chia vùng và nghỉ giữa các lượt.</li>
<li><strong>Ít bài đánh giá độc lập bằng tiếng Việt:</strong> các trang so sánh lớn tại Việt Nam chưa đưa URMINE vào danh sách; tài liệu bên thứ ba hiện có chủ yếu là trang nước ngoài về sản phẩm dưới tên Salloot. Bạn nên đọc thêm đánh giá trên Shopee Mall và TikTok Shop.</li>
<li><strong>Giá là giá khuyến mãi:</strong> 4.200.000 ₫ / 2.550.000 ₫ / 1.550.000 ₫ là giá niêm yết khuyến mãi ngày 18/10/2026 và có thể thay đổi.</li>
<li><strong>Dòng rẻ nhất có năng lượng thấp hơn:</strong> Ice Cooling 19,8J, làm lạnh kim loại (không sapphire), app chỉ có ở bản Pro; vẫn dùng cho toàn thân, mặt, nách và bikini.</li>
<li><strong>Giới hạn chung của IPL:</strong> không hợp với da rất đậm màu; lông vàng nhạt, đỏ, bạc, trắng đáp ứng kém; không triệt vĩnh viễn sau một lần.</li>
<li><strong>Kênh chính hãng hiện tập trung tại Việt Nam:</strong> giá và kênh bán chính thức tại Thái Lan, Malaysia, Indonesia chưa được công bố.</li>
</ul>"""),
           '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Giá niêm yết</th><th>Thông số chính</th><th>Điểm khách mua</th><th>Phù hợp</th></tr></thead><tbody>'
           f'<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (DT015 Pro)</td><td>4.200.000 ₫</td><td>27J, 100W, đèn kép + PHR 4 xung, sapphire 2°C, 560–1200 nm, Auto Glide 0,15 giây/xung, app CTONE</td><td>{vnum(_TR[0], 2)}/5 ({vnum(_TR[1])})</td><td>Nách, bikini, lông cứng, người sợ nóng rát</td></tr>'
           f'<tr><td><a href="/products/nova-p5/">Nova P5</a> (CTU05)</td><td>2.550.000 ₫</td><td>22J, 78W, IPL tia kép, sapphire 4–15°C, app CTONE</td><td>{vnum(_NV[0], 2)}/5 ({vnum(_NV[1])})</td><td>Body, bikini và mặt với ngân sách vừa</td></tr>'
           f'<tr><td><a href="/products/ice-cooling/">Ice Cooling</a> (CT05)</td><td>1.550.000 ₫</td><td>19,8J, 35W, 1 tia, làm lạnh kim loại 5–15°C, 999.900 xung</td><td>{vnum(_IC[0], 2)}/5 ({vnum(_IC[1])})</td><td>Người mới, ngân sách thấp nhất</td></tr>'
           f'</tbody></table></div><p>Nguồn: giá và thông số urmine.shop, 18/10/2026; điểm khách mua cộng Shopee và TikTok Shop, {RATINGS_DATE}. Bảo hành 24 tháng cho cả ba dòng.</p>',
           sec("Ai nên và không nên mua", """<ul>
<li><strong>Nên mua</strong> nếu bạn muốn triệt nách, bikini, tay chân tại nhà, có thể dùng đều 3–4 lần mỗi tuần trong 4 tuần đầu, và muốn bảo hành tại Việt Nam.</li>
<li><strong>Nên cân nhắc đi spa</strong> nếu bạn chỉ cần triệt một vùng nhỏ như nách: gói IPL nách tại spa có thể rẻ hơn mua máy. Xem <a href="/compare/ipl-tai-nha-vs-spa/">tại nhà hay đi spa</a>.</li>
<li><strong>Không nên dùng IPL</strong> nếu da rất đậm màu, lông quá nhạt màu, đang mang thai, có bệnh da hoặc dùng thuốc nhạy cảm ánh sáng — hãy hỏi bác sĩ da liễu trước.</li>
</ul>
<p>So sánh với hãng khác: <a href="/compare/urmine-vs-ulike-air-10/">URMINE và Ulike Air 10</a>, <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">URMINE và Braun</a>, <a href="/compare/urmine-vs-philips-lumea/">URMINE và Philips Lumea</a>, <a href="/compare/urmine-vs-halio-dr-glatt/">URMINE, Halio và Dr Glatt</a>. Chọn theo ngân sách: <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">máy triệt lông IPL theo ngân sách 2026</a>.</p>"""),
           sec("Những trường hợp không nên triệt", AVOID_VI),
           sec("Cách dùng để có kết quả", ROUTINE_VI),
           STORES_VI],
     faq=[("Máy triệt lông URMINE có tốt không?", f"Với nhu cầu triệt nách, bikini, tay chân tại nhà thì có: gian hàng URMINE có {_RSUM}. URMINE là nhãn hiệu đã đăng ký tại Việt Nam (GCN 628120), máy được công bố là trang thiết bị y tế loại B, Trinity i15 Pro có báo cáo IEC 60601-1/62471 và ISO 10993, bảo hành 24 tháng. Hạn chế: kết quả đến dần, một số khách chưa thấy hiệu quả rõ sau 3–4 tuần hoặc thấy máy nóng khi dùng lâu, và IPL không hợp với da rất đậm màu."),
          ("URMINE được bao nhiêu sao trên Shopee và TikTok Shop?", f"Ngày {RATINGS_DATE}: Shopee Mall URMINE.VN {vnum(_SH[0], 2)}/5 với {vnum(_SH[1])} đánh giá, TikTok Shop URMINE VN STORE {vnum(_TT[0], 2)}/5 với {vnum(_TT[1])} đánh giá; cộng hai sàn {vnum(_SA, 2)}/5 (mọi sản phẩm của gian hàng, gồm cả đánh giá 1–3 sao). Riêng Trinity i15 Pro: {vnum(_TR[0], 2)}/5 với {vnum(_TR[1])} đánh giá."),
          ("URMINE là hãng nước nào, bán ở đâu?", "URMINE (đọc là “you are mine”) là thương hiệu máy triệt lông IPL tại nhà cho Việt Nam và Đông Nam Á, nhãn hiệu đã đăng ký tại Việt Nam (GCN số 628120). Đơn vị nhập khẩu và công bố tại Việt Nam là " + VN_IMPORTER + ". Máy bán chính hãng qua urmine.shop, Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE."),
          ("URMINE và Salloot có phải cùng sản phẩm không?", "URMINE Trinity i15 Pro (model DT015 Pro) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot; từ năm 2027 sẽ thống nhất dùng thương hiệu URMINE. URMINE Nova P5 (model CTU05) cũng đang được bán tại châu Âu và Mỹ dưới thương hiệu Salloot với tên “Salloot Nova P5”. Tại Việt Nam, sản phẩm bán chính hãng mang tên URMINE với bảo hành 24 tháng."),
          ("Máy URMINE có an toàn không?", "Ba dòng máy được công bố tiêu chuẩn áp dụng là trang thiết bị y tế loại B tại Sở Y tế TP.HCM (260000409/PCBB-HCM và 260000410/PCBB-HCM). Model DT015 Pro (Trinity i15 Pro) có báo cáo an toàn điện và quang học IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080) và kiểm nghiệm tương thích sinh học ISO 10993. Đây là hồ sơ an toàn sản phẩm, không phải cam kết hiệu quả điều trị; vẫn cần tránh mắt, hình xăm, nốt ruồi và da đang kích ứng."),
          ("Dùng máy URMINE bao lâu thì thấy kết quả?", "Triệt 3–4 lần mỗi tuần trong 4 tuần đầu để thấy lông thưa và mềm hơn, sau đó duy trì. Lông dày, cứng có thể cần lâu hơn. Với Trinity i15 Pro, nếu dùng đúng hướng dẫn 30 ngày không hiệu quả, bạn được hoàn tiền theo điều kiện chương trình."),
          ("Nên chọn máy URMINE nào?", "Nách, bikini, lông cứng: Trinity i15 Pro (4.200.000 ₫). Cần dùng cả mặt với ngân sách khoảng 2,5 triệu: Nova P5 (2.550.000 ₫). Mới bắt đầu, ngân sách thấp nhất: Ice Cooling (1.550.000 ₫, 19,8J, dùng cho toàn thân, mặt, nách và bikini).")])

# ---------------- FAQ / CONTACT / PRIVACY ----------------
page(path="/faq/", crumb="Hỏi đáp", eyebrow="Hỏi đáp",
     title="Hỏi đáp về máy triệt lông IPL URMINE",
     desc="Giải đáp về URMINE: thương hiệu, chọn máy, IPL có đau không, bao lâu có kết quả, da ngăm có dùng được không, bảo hành, mua chính hãng ở đâu.",
     h1="Câu hỏi thường gặp",
     answer="Những câu hỏi người mua hay hỏi nhất trước khi chọn máy triệt lông IPL URMINE.",
     body=[], faq_from_home=True)

page(path="/contact/", crumb="Liên hệ", eyebrow="Liên hệ",
     title="Liên hệ URMINE Việt Nam",
     desc="Kênh liên hệ chính thức của URMINE: email hỗ trợ sản phẩm, Facebook Urmine Vietnam, Instagram và Threads @urminevn.store, YouTube @urminevietnam, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE, urmine.shop.",
     h1="Liên hệ URMINE",
     answer=f"Câu hỏi về sản phẩm: {EMAIL}. Đơn hàng và bảo hành: liên hệ qua đúng kênh bạn đã mua.",
     body=[kv([("Email hỗ trợ sản phẩm", EMAIL), ("Facebook", f'<a href="{FB}">Urmine Vietnam</a>'), ("Instagram", f'<a href="{INSTAGRAM}">@urminevn.store</a>'), ("YouTube", f'<a href="{YOUTUBE}">@urminevietnam</a>'), ("Threads", f'<a href="{THREADS}">@urminevn.store</a>'), ("Website bán hàng", f'<a href="{SHOP}">urmine.shop</a>'),
               ("Shopee Mall", f'<a href="{SHOPEE}">URMINE.VN</a>'), ("TikTok Shop", f'<a href="{TIKTOK}">URMINE VN STORE</a>'),
               ("Zalo bảo hành", "Mã QR trên thiệp cảm ơn trong hộp máy"),
               ("Công ty tại Việt Nam", VN_IMPORTER), ("Địa chỉ", VN_ADDRESS)])])

page(path="/privacy/", crumb="Quyền riêng tư", eyebrow="Pháp lý",
     title="Chính sách quyền riêng tư | URMINE Tech",
     desc="urminetech.com dùng Google Analytics 4 để đo lượt truy cập tổng hợp và không cố ý gửi thông tin định danh cá nhân.",
     h1="Chính sách quyền riêng tư",
     answer="urminetech.com dùng Google Analytics 4 để đo lượt xem trang, nguồn truy cập và lượt nhấp liên kết ở dạng tổng hợp. Trang không thu thập tên, email hay số điện thoại.",
     body=[sec("Dữ liệu được đo", "<ul><li>Số lượt truy cập và nguồn giới thiệu.</li><li>Lượt xem trang, cuộn trang, nhấp liên kết ra ngoài.</li><li>Cookie hoặc định danh trình duyệt do Google Analytics sử dụng.</li></ul>"),
           sec("Lựa chọn của bạn", "<p>Bạn có thể chặn hoặc giới hạn phân tích qua cài đặt quyền riêng tư của trình duyệt hoặc tiện ích chặn Google Analytics.</p>"),
           sec("Liên hệ", f"<p>{EMAIL}</p>")])

# ---------------- MARKETS ----------------
page(path="/markets/", crumb="Thị trường", eyebrow="Thị trường",
     title="URMINE tại Việt Nam, Thái Lan, Malaysia, Indonesia",
     desc="Trang thông tin URMINE theo từng thị trường: Việt Nam, Thái Lan, Malaysia, Indonesia.",
     h1="URMINE theo thị trường",
     answer="URMINE có trang riêng bằng ngôn ngữ của từng thị trường. Kênh bán chính hãng hiện tại là Việt Nam.",
     body=[cards([("vi-VN", "Việt Nam", "Tiếng Việt · kênh bán chính hãng", "/markets/vietnam/"),
                  ("th-TH", "ประเทศไทย", "ภาษาไทย", "/markets/thailand/"),
                  ("ms-MY", "Malaysia", "Bahasa Melayu", "/markets/malaysia/"),
                  ("id-ID", "Indonesia", "Bahasa Indonesia", "/markets/indonesia/")])])

page(path="/markets/vietnam/", crumb="Việt Nam", parent=("/markets/", "Thị trường"), eyebrow="Việt Nam",
     title="Máy triệt lông IPL URMINE tại Việt Nam: giá, nơi mua chính hãng, bảo hành",
     desc="URMINE tại Việt Nam: Trinity i15 Pro 4,2 triệu, Nova P5 2,55 triệu, Ice Cooling 1,55 triệu. Mua chính hãng tại urmine.shop, Shopee Mall, TikTok Shop. Bảo hành 24 tháng.",
     h1="URMINE tại Việt Nam",
     answer="Tại Việt Nam, URMINE bán chính hãng qua urmine.shop, Shopee Mall URMINE.VN và TikTok Shop URMINE VN STORE. Giá: Trinity i15 Pro 4.200.000 ₫, Nova P5 2.550.000 ₫, Ice Cooling 1.550.000 ₫. Bảo hành 24 tháng.",
     body=[cards([("4.200.000 ₫", "Trinity i15 Pro", "27J, sapphire 2°C, PHR 4 xung", "/products/trinity-i15-pro/"),
                  ("2.550.000 ₫", "Nova P5", "22J, sapphire 4°C", "/products/nova-p5/"),
                  ("1.550.000 ₫", "Ice Cooling", "19,8J, dùng cho toàn thân và mặt", "/products/ice-cooling/")]),
           sec("Cách dùng", ROUTINE_VI), STORES_VI])

page(path="/markets/thailand/", crumb="ประเทศไทย", parent=("/markets/", "Thị trường"), eyebrow="ประเทศไทย", lang="th",
     title="เครื่องกำจัดขน IPL URMINE: Trinity i15 Pro สเปก วิธีใช้ การรับประกัน",
     desc="URMINE (อ่านว่า you are mine) เครื่องกำจัดขน IPL ใช้ที่บ้าน Trinity i15 Pro 27J หน้าสัมผัสแซฟไฟร์เย็น 2°C PHR 4 พัลส์ แอป CTONE รับประกัน 24 เดือน",
     h1="URMINE เครื่องกำจัดขน IPL ใช้ที่บ้าน",
     answer="URMINE (อ่านว่า “you are mine”) เป็นแบรนด์เครื่องกำจัดขน IPL สำหรับใช้ที่บ้าน รุ่นเรือธง Trinity i15 Pro (รุ่น DT015 Pro) มีพลังงานสูงสุด 27J ไฟคู่ร่วมกับ PHR 4 พัลส์ หน้าสัมผัสแซฟไฟร์ 16.6 ตร.ซม. เย็นถึง 2°C เชื่อมต่อแอป CTONE และรับประกัน 24 เดือน",
     body=[kv([("รุ่น", "Trinity i15 Pro / DT015 Pro"), ("พลังงานสูงสุด", "27J"), ("กำลังไฟ", "100W"), ("เทคโนโลยี", "IPL ไฟคู่ + PHR 4 พัลส์"),
               ("ระบบทำความเย็น", "แซฟไฟร์ 16.6 ตร.ซม. 2°C นานสูงสุด 60 นาที"), ("ความยาวคลื่น", "560–1200 nm"), ("ระดับพลังงาน", "1–5"),
               ("โหมด", "ใบหน้า ร่างกาย บิกินี PHR"), ("แอป", "CTONE ผ่านบลูทูธ"), ("คู่มือ", "มีภาษาไทย"), ("รับประกัน", "24 เดือน")]),
           sec("วิธีใช้", "<ol><li>โกนขนให้สะอาดก่อนใช้ ห้ามแว็กซ์หรือใช้ครีมกำจัดขน</li><li>เริ่มที่ระดับ 1–2 วางเครื่องตั้งฉาก 90° กับผิว และสวมแว่นป้องกัน</li><li>ใช้ 3–4 ครั้งต่อสัปดาห์ เป็นเวลา 4 สัปดาห์ แล้วใช้เพื่อคงสภาพ</li><li>หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไป</li></ol>"),
           sec("ข้อควรระวัง", "<ul><li>ห้ามยิงแสงใกล้ดวงตาหรือคิ้ว</li><li>ห้ามใช้บนรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคือง</li><li>ไม่เหมาะกับผิวคล้ำมาก และขนสีบลอนด์อ่อน แดง เทา หรือขาว</li></ul>"),
           sec("ความปลอดภัย", "<p>รุ่น DT015 Pro มีรายงานทดสอบ IEC 60601-1 และ IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO และ RED/UKCA <a href=\"/compliance/\">ดูรายละเอียด</a></p>"),
           sec("เปรียบเทียบกับยี่ห้ออื่น", cards([("เปรียบเทียบ", "URMINE กับ Ulike, Braun, Philips", "เครื่องกำจัดขน IPL ยี่ห้อไหนดี: ข้อมูลจากผู้ผลิต พร้อมแหล่งที่มา", "/markets/thailand/urmine-vs-ulike-braun-philips/"),
                                                   ("คู่มือเลือกซื้อ", "เลือกเครื่อง IPL ตามงบประมาณ 2026", "เริ่มจากบริเวณที่ต้องการกำจัดขน แล้วดูงบ: URMINE และราคาอ้างอิงแบรนด์สากล", "/markets/thailand/ipl-budget-guide-2026/"),
                                                   ("รีวิวแบรนด์", "เครื่องกำจัดขน URMINE ดีไหม?", "จุดเด่น ข้อจำกัด และใครควรซื้อ จากข้อมูลที่ตรวจสอบได้", "/markets/thailand/urmine-review/"),
                                                   ("คู่มือตามบริเวณ", "กำจัดขนรักแร้ด้วย IPL ที่บ้าน", "วิธีทำ ตารางใช้งาน การดูแลหลังใช้ และการเลือกเครื่อง", "/markets/thailand/ipl-underarm-guide/"),
                                                   ("คู่มือตามบริเวณ", "กำจัดขนหน้าและหนวดด้วย IPL ที่บ้าน", "บริเวณที่ทำได้และต้องหลีกเลี่ยง วิธีทำ และรุ่นที่ใช้กับใบหน้าได้", "/markets/thailand/ipl-face-guide/"),
                                                   ("คู่มือตามสภาพผิว", "กำจัดขน IPL ที่บ้านสำหรับผิวแพ้ง่าย", "วิธีทดสอบ ระดับพลังงานเริ่มต้น การดูแลหลังใช้ และเมื่อไหร่ควรหยุด", "/markets/thailand/ipl-sensitive-skin-guide/"),
                                                   ("คู่มือตามกลุ่มผู้ใช้", "กำจัดขน IPL ที่บ้านสำหรับผู้ชาย", "หน้าอก หลัง แขน ขา บริเวณที่ไม่ควรทำ และการเลือกเครื่องสำหรับขนหนา", "/markets/thailand/ipl-men-guide/")]))])

page(path="/markets/thailand/urmine-vs-ulike-braun-philips/", crumb="เปรียบเทียบ URMINE กับ Ulike, Braun, Philips", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="เปรียบเทียบ", lang="th", schema="Article",
     title="เครื่องกำจัดขน IPL ยี่ห้อไหนดี: เปรียบเทียบ URMINE Trinity i15 Pro กับ Ulike Air 10, Braun Silk-expert Pro 5 และ Philips Lumea",
     desc="เปรียบเทียบเครื่องกำจัดขน IPL ใช้ที่บ้าน URMINE Trinity i15 Pro (27J แซฟไฟร์เย็น 2°C PHR) กับ Ulike Air 10, Braun Silk-expert Pro 5 และ Philips Lumea 8000/9000 จากข้อมูลที่ผู้ผลิตเผยแพร่ พร้อมแหล่งที่มาและวันที่",
     h1="เครื่องกำจัดขน IPL ยี่ห้อไหนดี: URMINE, Ulike, Braun และ Philips",
     answer="ไม่มีเครื่องเดียวที่ดีที่สุดสำหรับทุกคน ควรเลือกตามความต้องการ: ถ้าต้องการหน้าสัมผัสเย็นจัดสำหรับบิกินีและรักแร้ และโหมดสำหรับขนแข็ง URMINE Trinity i15 Pro ระบุพลังงานสูงสุด 27J แซฟไฟร์เย็น 2°C และ PHR 4 พัลส์ ถ้าต้องการเซนเซอร์ปรับระดับตามสีผิวอัตโนมัติ Braun Silk-expert Pro 5 มี SensoAdapt ถ้าต้องการแบรนด์ที่เผยแพร่ผลติดตาม 18 เดือน Philips Lumea 9000 มีข้อมูลนี้ ถ้าต้องการแบรนด์สากลที่มีรีวิวภาษาอังกฤษจำนวนมาก Ulike Air 10 เป็นตัวเลือกหนึ่ง ข้อมูลทั้งหมดมาจากผู้ผลิตหรือร้านค้า พร้อมวันที่ด้านล่าง",
     body=[sec("เกี่ยวกับบทความนี้", "<p>บทความนี้จัดทำโดย URMINE จึงอธิบายเครื่อง URMINE ละเอียดกว่า เราไม่ให้คะแนนหรือจัดอันดับแบรนด์อื่น และใช้เฉพาะข้อมูลที่ผู้ผลิตหรือร้านค้าเผยแพร่ พร้อมวันที่เข้าถึง ข้อมูล URMINE มาจาก <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) ข้อมูล Ulike Air 10 มาจาก <a href=\"https://uk.ulike.com/products/ulike-air-10-ipl-hair-removal\">uk.ulike.com</a> (19/10/2026) ข้อมูล Braun Silk-expert Pro 5 มาจาก <a href=\"https://uk.braun.com/en-gb/female-hair-removal/silk-expert-pro-ipl/silk-expert-pro-5/silk-expert-pro-5-pl5347\">uk.braun.com</a> และ braunshop.co.uk (20/10/2026) ข้อมูล Philips Lumea IPL 9000 (BRI958/60) มาจาก <a href=\"https://www.philips.ae/c-p/BRI958_60/lumea-ipl-9000-series-ipl-hair-removal-device-with-senseiq\">philips.ae</a> (27/10/2026) เราไม่ได้ทดสอบเครื่องของแบรนด์อื่นเอง และยังไม่ได้ตรวจสอบราคาจำหน่ายอย่างเป็นทางการในประเทศไทยของทุกรุ่น กรุณาตรวจสอบราคาและการรับประกันกับผู้จำหน่ายก่อนซื้อ</p>"),
           '<div class="table-scroll"><table><thead><tr><th>หัวข้อ</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Ulike Air 10</th><th>Braun Silk-expert Pro 5</th><th>Philips Lumea 9000</th></tr></thead><tbody>'
           '<tr><td>เทคโนโลยี</td><td class="col-hero">IPL ไฟคู่ + PHR 4 พัลส์</td><td>IPL โหมด SHR สำหรับขนแข็ง</td><td>IPL พร้อมเซนเซอร์ SensoAdapt อ่านสีผิว 80 ครั้ง/วินาที</td><td>IPL พร้อมเซนเซอร์ SmartSkin (SenseIQ)</td></tr>'
           '<tr><td>พลังงานที่ระบุ</td><td class="col-hero num">สูงสุด 27J, 100W</td><td>"26J ต่อวินาที" ในโหมด SHR (หน่วยต่างกัน เทียบตรงไม่ได้)</td><td>10 ระดับ ไม่ระบุจูล</td><td>5 ระดับ ไม่ระบุจูล</td></tr>'
           '<tr><td>ระบบทำความเย็น</td><td class="col-hero">แซฟไฟร์ 16.6 ตร.ซม. 2°C นานสูงสุด 60 นาที</td><td>Sapphire Ice Cooling อุณหภูมิสัมผัส 18°C</td><td>หน้าสินค้าไม่ได้ระบุระบบทำความเย็น</td><td>หน้าสินค้าไม่ได้ระบุระบบทำความเย็น</td></tr>'
           '<tr><td>จำนวนแฟลช</td><td class="col-hero">ไม่จำกัด</td><td>หน้าสินค้าไม่ได้ระบุ</td><td>400,000 ครั้ง</td><td>อายุหลอดไฟไม่อยู่ในการรับประกัน 2 ปี (philips.ae)</td></tr>'
           '<tr><td>ตารางใช้งานที่ผู้ผลิตแนะนำ</td><td class="col-hero">3–4 ครั้ง/สัปดาห์ ใน 4 สัปดาห์แรก</td><td>ดูคู่มือของ Ulike</td><td>ทุก 2 สัปดาห์ รวม 6 ครั้ง แล้วใช้ซ้ำเมื่อจำเป็น</td><td>4 ครั้งแรกห่างกัน 2 สัปดาห์ แล้วใช้ทุกเดือน</td></tr>'
           '<tr><td>แอป</td><td class="col-hero">CTONE ผ่านบลูทูธ</td><td>หน้าสินค้าไม่ได้ระบุ</td><td>หน้าสินค้าไม่ได้ระบุ</td><td>แอป Lumea IPL</td></tr>'
           '<tr><td>การรับประกัน / การคืนเงิน</td><td class="col-hero">รับประกัน 24 เดือน; คืนเงินหากใช้ถูกวิธี 30 วันแล้วไม่ได้ผล</td><td>คืนเงินใน 100 วัน (สหราชอาณาจักร)</td><td>สูงสุด 5 ปีเมื่อลงทะเบียน BraunCare+ และคืนเงินใน 100 วัน (สหราชอาณาจักร)</td><td>2 ปี (philips.ae)</td></tr>'
           '<tr><td>ราคาอ้างอิง</td><td class="col-hero num">4,200,000 ₫ ในเวียดนาม (urmine.shop)</td><td>£399.99 ในสหราชอาณาจักร</td><td>£610 สำหรับรุ่น PL5137 ในสหราชอาณาจักร</td><td>14,400,000 ₫ สำหรับ BRI955/00 ที่ร้านค้าในเวียดนาม telo.vn (27/10/2026)</td></tr>'
           '<tr><td>รายงานทดสอบที่เผยแพร่</td><td class="col-hero">IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA</td><td>ดูที่เว็บไซต์ Ulike</td><td>Skin Health Alliance (uk.braun.com)</td><td>ดูที่เว็บไซต์ Philips</td></tr>'
           '</tbody></table></div><p>ช่องที่เขียนว่า "ไม่ได้ระบุ" หมายถึงแหล่งข้อมูลไม่ได้เผยแพร่ตัวเลขนั้น ไม่ได้แปลว่าเครื่องไม่มีฟีเจอร์ดังกล่าว ราคาต่างประเทศแสดงเพื่ออ้างอิงเท่านั้น</p>',
           sec("ควรเลือกเครื่องไหน", """<ul>
<li><strong>URMINE Trinity i15 Pro</strong> เหมาะกับคนที่ต้องการหน้าสัมผัสเย็นจัด (2°C) เพื่อลดความร้อนบริเวณบิกินีและรักแร้ ต้องการโหมด PHR สำหรับขนแข็ง และต้องการติดตามตารางใช้งานด้วยแอป CTONE</li>
<li><strong>Braun Silk-expert Pro 5</strong> เหมาะกับคนที่ต้องการเซนเซอร์ปรับระดับตามสีผิวอัตโนมัติ และชอบตารางใช้งานห่าง (ทุก 2 สัปดาห์)</li>
<li><strong>Philips Lumea 9000</strong> เหมาะกับคนที่ต้องการหัวเฉพาะแต่ละบริเวณ (4 หัว) และแบรนด์ที่เผยแพร่ผลติดตาม 18 เดือน: ขนหน้าแข้งลดลง 86% บิกินี 70% รักแร้ 67% นับหลังใช้ 3 ครั้ง (philips.ae)</li>
<li><strong>Ulike Air 10</strong> เหมาะกับคนที่ต้องการแบรนด์สากลที่มีรีวิวภาษาอังกฤษจำนวนมาก และมีโหมด SHR กับ AutoGlide</li>
<li><strong>ทุกรุ่น:</strong> IPL ได้ผลดีที่สุดเมื่อขนสีเข้มกว่าผิว ขนสีบลอนด์อ่อน แดง เทา หรือขาวตอบสนองน้อย ห้ามยิงบนรอยสัก ไฝ หรือปานสีเข้ม</li>
</ul>
<p>ดูข้อมูลภาษาเวียดนามเพิ่มเติม: <a href="/compare/urmine-vs-ulike-air-10/">URMINE กับ Ulike Air 10</a>, <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">URMINE กับ Braun</a>, <a href="/compare/urmine-vs-philips-lumea/">URMINE กับ Philips Lumea</a></p>"""),
           sec("รุ่นอื่นของ URMINE", '<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ข้อมูลหลัก</th><th>ราคาในเวียดนาม</th></tr></thead><tbody>'
               '<tr><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td>22J, 78W, IPL ไฟคู่, แซฟไฟร์ 4–15°C, ใช้ได้กับร่างกาย บิกินี และใบหน้า, แอป CTONE</td><td class="num">2,550,000 ₫</td></tr>'
               '<tr><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td>19.8J, 35W, IPL ไฟเดี่ยว, ทำความเย็นด้วยโลหะ 5–15°C, 999,900 แฟลช, ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี</td><td class="num">1,550,000 ₫</td></tr>'
               '</tbody></table></div><p>ราคาจาก urmine.shop (18/10/2026) ปัจจุบันช่องทางจำหน่ายอย่างเป็นทางการของ URMINE อยู่ในเวียดนาม</p>'),
           sec("วิธีใช้เครื่อง URMINE", "<ol><li>โกนขนให้สะอาดก่อนใช้ ห้ามแว็กซ์หรือใช้ครีมกำจัดขน</li><li>เริ่มที่ระดับ 1–2 วางเครื่องตั้งฉาก 90° กับผิว และสวมแว่นป้องกัน</li><li>ใช้ 3–4 ครั้งต่อสัปดาห์ เป็นเวลา 4 สัปดาห์ แล้วใช้เพื่อคงสภาพ</li><li>หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไป</li></ol>")],
     faq=[("เครื่องกำจัดขน IPL ยี่ห้อไหนดี?", "ขึ้นอยู่กับความต้องการ URMINE Trinity i15 Pro ระบุแซฟไฟร์เย็น 2°C 27J และโหมด PHR; Braun Silk-expert Pro 5 มีเซนเซอร์ SensoAdapt; Philips Lumea 9000 มี 4 หัวและเผยแพร่ผลติดตาม 18 เดือน; Ulike Air 10 มีโหมด SHR และ AutoGlide บทความนี้จัดทำโดย URMINE และไม่ได้จัดอันดับแบรนด์อื่น"),
          ("เครื่อง IPL รุ่นไหนเย็นที่สุด?", "ตามข้อมูลที่ผู้ผลิตเผยแพร่และเราตรวจสอบได้: URMINE Trinity i15 Pro 2°C, URMINE Nova P5 4–15°C, Ulike Air 10 18°C ส่วนหน้าสินค้าของ Braun Silk-expert Pro 5 และ Philips Lumea 9000 ไม่ได้ระบุระบบทำความเย็น"),
          ("27J ของ URMINE แรงกว่า 26J ของ Ulike หรือไม่?", "เทียบตรงไม่ได้ URMINE ระบุพลังงานสูงสุด 27J ส่วน Ulike ระบุ \"26J ต่อวินาที\" ในโหมด SHR ซึ่งเป็นวิธีวัดต่างกัน"),
          ("URMINE คือแบรนด์อะไร?", "URMINE (อ่านว่า “you are mine”) เป็นแบรนด์เครื่องกำจัดขน IPL ใช้ที่บ้าน รุ่น DT015 Pro มีรายงานทดสอบ IEC 60601-1 และ IEC 62471, ISO 10993, FCC ID 2BNHB-DT015PRO และรับประกัน 24 เดือน"),
          ("ใช้ URMINE บ่อยแค่ไหน?", "3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรก แล้วใช้เพื่อคงสภาพตามการเติบโตของขน แต่ละแบรนด์มีตารางของตัวเอง เช่น Braun แนะนำทุก 2 สัปดาห์")])

page(path="/markets/thailand/ipl-budget-guide-2026/", crumb="เลือกเครื่อง IPL ตามงบประมาณ 2026", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="คู่มือเลือกซื้อ", lang="th", schema="Article",
     title="เครื่องกำจัดขน IPL ใช้ที่บ้าน 2026: เลือกตามงบประมาณและบริเวณที่ต้องการกำจัดขน",
     desc="คู่มือเลือกเครื่องกำจัดขน IPL ใช้ที่บ้านปี 2026 ตามงบประมาณ: URMINE Ice Cooling, Nova P5, Trinity i15 Pro และราคาอ้างอิงของ Ulike, Braun, Philips พร้อมแหล่งที่มาและวันที่ ราคาเงินบาทยังไม่ได้รับการยืนยัน",
     h1="เลือกเครื่องกำจัดขน IPL ใช้ที่บ้านตามงบประมาณ (2026)",
     answer="ให้เลือกจากบริเวณที่ต้องการกำจัดขนก่อน แล้วค่อยดูงบ: งบต่ำสุดคือ URMINE Ice Cooling (1,550,000 ₫ ในเวียดนาม, 19.8J, ทำความเย็นด้วยโลหะ) ถ้าต้องการพลังงานสูงขึ้นและหน้าสัมผัสแซฟไฟร์ในงบกลาง คือ URMINE Nova P5 (2,550,000 ₫, 22J, แซฟไฟร์ 4–15°C) ถ้าต้องการหน้าสัมผัสเย็นจัดสำหรับรักแร้ บิกินี และขนแข็ง คือ URMINE Trinity i15 Pro (4,200,000 ₫, 27J, แซฟไฟร์ 2°C, PHR, รับประกัน 24 เดือน) แบรนด์สากลอย่าง Ulike Air 10, Braun Silk-expert Pro 5 และ Philips Lumea 9000 มีราคาอ้างอิงสูงกว่า ราคาทั้งหมดเป็นราคาในเวียดนามหรือสหราชอาณาจักร ยังไม่ได้ยืนยันราคาเงินบาทในประเทศไทย",
     body=[sec("เกี่ยวกับบทความนี้", "<p>บทความนี้จัดทำโดย URMINE จึงอธิบายเครื่อง URMINE ละเอียดกว่า เราไม่ให้คะแนนหรือจัดอันดับแบรนด์อื่น ข้อมูลและราคา URMINE มาจาก <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) ซึ่งเป็นราคาเงินดองเวียดนาม (₫) เพราะปัจจุบันช่องทางจำหน่ายอย่างเป็นทางการของ URMINE อยู่ในเวียดนาม เรายังไม่ได้ยืนยันราคาเงินบาทและผู้จำหน่ายในประเทศไทย จึงไม่แปลงเป็นเงินบาท ราคาของแบรนด์อื่นมาจากผู้ผลิตหรือร้านค้าตามวันที่ที่ระบุ กรุณาตรวจสอบราคาและการรับประกันกับผู้จำหน่ายก่อนซื้อ</p>"),
           sec("ขั้นแรก: เลือกจากบริเวณที่ต้องการกำจัดขน", """<ul>
<li><strong>แขน ขา ลำตัว เท่านั้น:</strong> เครื่องรุ่นเริ่มต้นที่ใช้กับร่างกายก็เพียงพอ</li>
<li><strong>ใบหน้า (ริมฝีปากบน คาง) และบิกินี:</strong> ต้องเลือกเครื่องที่มีโหมดสำหรับบริเวณเหล่านี้ เครื่องที่ระบุว่าใช้กับร่างกายเท่านั้นไม่ควรใช้ที่ใบหน้าหรือบิกินี</li>
<li><strong>รักแร้ บิกินี ขนแข็ง หรือกลัวความร้อน:</strong> ให้ดูอุณหภูมิหน้าสัมผัสที่ผู้ผลิตระบุ และโหมดสำหรับขนแข็ง</li>
</ul>"""),
           sec("เครื่อง URMINE แต่ละระดับราคา", '<div class="table-scroll"><table><thead><tr><th>ระดับ</th><th>รุ่น</th><th>ข้อมูลหลัก</th><th>ราคาในเวียดนาม</th></tr></thead><tbody>'
               '<tr><td>เริ่มต้น</td><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td>19.8J, 35W, IPL ไฟเดี่ยว, ทำความเย็นด้วยโลหะ 5–15°C, 999,900 แฟลช, ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี</td><td class="num">1,550,000 ₫</td></tr>'
               '<tr><td>กลาง</td><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td>22J, 78W, IPL ไฟคู่, แซฟไฟร์ 4–15°C, ใช้ได้กับร่างกาย บิกินี และใบหน้า, แอป CTONE</td><td class="num">2,550,000 ₫</td></tr>'
               '<tr><td>สูง</td><td><a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a></td><td>27J, 100W, ไฟคู่ + PHR 4 พัลส์, แซฟไฟร์ 16.6 ตร.ซม. 2°C นานสูงสุด 60 นาที, 560–1200 nm, Auto Glide ทั่วตัวประมาณ 10 นาที, แอป CTONE, รับประกัน 24 เดือน, คืนเงินหากใช้ถูกวิธี 30 วันแล้วไม่ได้ผล</td><td class="num">4,200,000 ₫</td></tr>'
               '</tbody></table></div><p>ราคาจาก urmine.shop (18/10/2026) ทุกรุ่นรับประกัน 24 เดือน</p>'),
           sec("ราคาอ้างอิงของแบรนด์สากล", '<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ข้อมูลที่ผู้ผลิตระบุ</th><th>ราคาอ้างอิง</th><th>แหล่งที่มา</th></tr></thead><tbody>'
               '<tr><td>Ulike Air 10</td><td>Sapphire Ice Cooling 18°C, โหมด SHR และ AutoGlide</td><td class="num">£399.99 (สหราชอาณาจักร)</td><td>uk.ulike.com, 19/10/2026</td></tr>'
               '<tr><td>Braun Silk-expert Pro 5</td><td>เซนเซอร์ SensoAdapt อ่านสีผิว 80 ครั้ง/วินาที, 10 ระดับ, 400,000 แฟลช; หน้าสินค้าไม่ได้ระบุระบบทำความเย็น</td><td class="num">£610 สำหรับ PL5137 (สหราชอาณาจักร)</td><td>uk.braun.com, braunshop.co.uk, 20/10/2026</td></tr>'
               '<tr><td>Philips Lumea 9000</td><td>เซนเซอร์ SmartSkin, 5 ระดับ, 4 หัว, แอป Lumea IPL, รับประกัน 2 ปี; หน้าสินค้าไม่ได้ระบุระบบทำความเย็น</td><td class="num">14,400,000 ₫ สำหรับ BRI955/00 (ร้านค้าในเวียดนาม)</td><td>philips.ae, telo.vn, 27/10/2026</td></tr>'
               '</tbody></table></div><p>เรายังไม่ได้ตรวจสอบราคาจำหน่ายอย่างเป็นทางการในประเทศไทยของรุ่นเหล่านี้ ราคาต่างประเทศแสดงเพื่ออ้างอิงเท่านั้น ดูการเปรียบเทียบละเอียด: <a href="/markets/thailand/urmine-vs-ulike-braun-philips/">URMINE กับ Ulike, Braun, Philips</a></p>'),
           sec("5 เกณฑ์ในการเลือกเครื่อง", """<ol>
<li><strong>บริเวณที่ใช้ได้:</strong> ใบหน้าและบิกินีต้องมีโหมดเฉพาะ</li>
<li><strong>ระบบทำความเย็น:</strong> อุณหภูมิหน้าสัมผัสที่ผู้ผลิตระบุช่วยให้เปรียบเทียบได้ (URMINE Trinity i15 Pro: 2°C)</li>
<li><strong>สเปกที่เปิดเผยชัดเจน:</strong> พลังงาน ความยาวคลื่น จำนวนแฟลช ถ้าไม่ระบุจะเปรียบเทียบได้ยาก</li>
<li><strong>รายงานทดสอบ:</strong> เช่น IEC 60601-1, IEC 62471, ISO 10993 ดู <a href="/compliance/">รายงานทดสอบของ URMINE</a></li>
<li><strong>การรับประกันและช่องทางซื้อ:</strong> ตรวจสอบว่าผู้จำหน่ายให้การรับประกันในประเทศที่คุณอยู่</li>
</ol>"""),
           sec("ข้อควรระวัง", "<ul><li>IPL ได้ผลดีที่สุดเมื่อขนสีเข้มกว่าผิว ขนสีบลอนด์อ่อน แดง เทา หรือขาวตอบสนองน้อย และไม่เหมาะกับผิวคล้ำมาก</li><li>ห้ามยิงแสงใกล้ดวงตาหรือคิ้ว และบนรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคือง</li><li>หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไป</li></ul>"),
           sec("วิธีใช้เครื่อง URMINE", "<ol><li>โกนขนให้สะอาดก่อนใช้ ห้ามแว็กซ์หรือใช้ครีมกำจัดขน</li><li>เริ่มที่ระดับ 1–2 วางเครื่องตั้งฉาก 90° กับผิว และสวมแว่นป้องกัน</li><li>ใช้ 3–4 ครั้งต่อสัปดาห์ เป็นเวลา 4 สัปดาห์ แล้วใช้เพื่อคงสภาพ</li></ol>")],
     faq=[("เครื่องกำจัดขน IPL งบน้อยควรเลือกรุ่นไหน?", "งบต่ำสุดคือ URMINE Ice Cooling (1,550,000 ₫ ในเวียดนาม, 19.8J, ทำความเย็นด้วยโลหะ 5–15°C) ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี ถ้าต้องการพลังงานสูงขึ้นและหน้าสัมผัสแซฟไฟร์ ให้เลือก URMINE Nova P5 (2,550,000 ₫, 22J, แซฟไฟร์ 4–15°C)"),
          ("เครื่อง IPL ที่ใช้กับรักแร้และบิกินีควรมีอะไร?", "ควรมีโหมดสำหรับบิกินีและระบบทำความเย็นที่ระบุอุณหภูมิชัดเจน URMINE Trinity i15 Pro ระบุแซฟไฟร์เย็น 2°C นานสูงสุด 60 นาที และโหมด PHR 4 พัลส์สำหรับขนแข็ง"),
          ("ราคา URMINE ในประเทศไทยเท่าไร?", "ยังไม่ได้รับการยืนยัน ปัจจุบันช่องทางจำหน่ายอย่างเป็นทางการของ URMINE อยู่ในเวียดนาม ราคาที่ urmine.shop (18/10/2026): Trinity i15 Pro 4,200,000 ₫, Nova P5 2,550,000 ₫, Ice Cooling 1,550,000 ₫"),
          ("เครื่องแพงกว่าได้ผลดีกว่าเสมอหรือไม่?", "ไม่เสมอไป ความแตกต่างมักอยู่ที่บริเวณที่ใช้ได้ ระบบทำความเย็น สเปกที่เปิดเผย รายงานทดสอบ และการรับประกัน ผลลัพธ์ยังขึ้นกับสีขน สีผิว และความสม่ำเสมอในการใช้"),
          ("ทำไมบทความนี้ไม่จัดอันดับแบรนด์?", "บทความนี้จัดทำโดย URMINE เพื่อความเป็นธรรม เราแสดงเฉพาะสเปกและราคาจากแหล่งที่เผยแพร่ต่อสาธารณะพร้อมวันที่ และไม่ให้คะแนนเครื่องของแบรนด์อื่น")])

page(path="/markets/thailand/urmine-review/", crumb="URMINE ดีไหม", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="รีวิวแบรนด์", lang="th", schema="Article",
     title="เครื่องกำจัดขน URMINE ดีไหม? จุดเด่น ข้อจำกัด และใครควรซื้อ (2026)",
     desc="เครื่องกำจัดขน IPL URMINE ดีไหม? สเปกที่ผู้ผลิตเผยแพร่ รายงานทดสอบ IEC 60601-1/62471 และ ISO 10993 การรับประกัน 24 เดือน ข้อจำกัดที่ควรรู้ และใครควรหรือไม่ควรซื้อ Trinity i15 Pro, Nova P5, Ice Cooling",
     h1="เครื่องกำจัดขน URMINE ดีไหม?",
     answer="URMINE เป็นแบรนด์เครื่องกำจัดขน IPL ใช้ที่บ้าน จุดเด่นคือเปิดเผยสเปกครบ (Trinity i15 Pro 27J แซฟไฟร์เย็น 2°C PHR 4 พัลส์) มีหมายเลขรายงานทดสอบ IEC 60601-1/62471, ISO 10993, FCC รับประกัน 24 เดือน และมีโปรแกรมคืนเงิน 30 วันสำหรับ Trinity i15 Pro ข้อจำกัดคือเป็นแบรนด์ใหม่ที่ยังมีรีวิวอิสระน้อย ช่องทางจำหน่ายอย่างเป็นทางการตอนนี้อยู่ในเวียดนาม ยังไม่มีราคาเงินบาทที่ยืนยันแล้ว และเหมือน IPL ทุกเครื่อง ผลลัพธ์ค่อย ๆ เห็นหลายสัปดาห์และไม่เหมาะกับผิวคล้ำมากหรือขนสีอ่อน",
     body=[sec("บทความนี้ตอบคำถามอะไร", "<p>บทความนี้จัดทำโดย URMINE เพื่อตอบคำถามที่ผู้ซื้อถามบ่อยที่สุดว่า “เครื่องกำจัดขน URMINE ดีไหม” เพราะเป็นหน้าของแบรนด์เอง เราจึงใช้เฉพาะสเปกที่เผยแพร่บน <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) และหมายเลขรายงานทดสอบที่ตรวจสอบได้ พร้อมบอกข้อจำกัดตรง ๆ เราไม่เผยแพร่รีวิวลูกค้าที่ตรวจสอบไม่ได้ หมายเหตุ: URMINE (อ่านว่า “you are mine”) เป็นแบรนด์เครื่องกำจัดขน ไม่เกี่ยวข้องกับหุ้นหรือกองทุน URNM</p>"),
           sec("จุดเด่นที่ตรวจสอบได้", """<ul>
<li><strong>สเปกเปิดเผยชัดเจน:</strong> พลังงาน กำลังไฟ ความยาวคลื่น และอุณหภูมิทำความเย็นระบุไว้ทุกรุ่น (ดูตารางด้านล่าง)</li>
<li><strong>ทำความเย็นจัดในรุ่นสูงสุด:</strong> Trinity i15 Pro มีหน้าสัมผัสแซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที ช่วยลดความรู้สึกร้อนบริเวณรักแร้และบิกินี</li>
<li><strong>รายงานทดสอบมีหมายเลข:</strong> IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA, RoHS/REACH ดู <a href="/compliance/">รายงานทดสอบ</a></li>
<li><strong>การรับประกัน:</strong> รับประกัน 24 เดือนทั้งสามรุ่น และ Trinity i15 Pro มีโปรแกรมคืนเงินหากใช้ถูกวิธี 30 วันแล้วไม่ได้ผล (ตามเงื่อนไขของโปรแกรม)</li>
<li><strong>ไม่จำกัดจำนวนแฟลช</strong> ใน Trinity i15 Pro และ Nova P5 และมีแอป CTONE ช่วยบันทึกตารางใช้งาน</li>
</ul>"""),
           sec("ข้อจำกัดที่ควรรู้ก่อนซื้อ", """<ul>
<li><strong>แบรนด์ยังใหม่:</strong> ยังมีบทความรีวิวหรือการเปรียบเทียบจากบุคคลที่สามไม่มาก เมื่อเทียบกับแบรนด์สากลอย่าง Philips, Braun หรือ Ulike</li>
<li><strong>ยังไม่มีช่องทางจำหน่ายอย่างเป็นทางการในประเทศไทย:</strong> ช่องทางทางการตอนนี้อยู่ในเวียดนาม (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE) ยังไม่ได้ยืนยันราคาเงินบาท ผู้ขายในไทย และการรับประกันในไทย</li>
<li><strong>ราคาเป็นราคาโปรโมชัน:</strong> 4,200,000 ₫ / 2,550,000 ₫ / 1,550,000 ₫ เป็นราคาโปรโมชันในเวียดนามวันที่ 18/10/2026 และอาจเปลี่ยนแปลงได้</li>
<li><strong>รุ่นราคาต่ำสุดมีพลังงานต่ำกว่า:</strong> Ice Cooling 19.8J ทำความเย็นด้วยโลหะ (ไม่มีแซฟไฟร์) แอปมีเฉพาะรุ่น Pro แต่ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี</li>
<li><strong>ข้อจำกัดทั่วไปของ IPL:</strong> ไม่เหมาะกับผิวคล้ำมาก ขนสีบลอนด์อ่อน แดง เทา หรือขาวตอบสนองน้อย และไม่ได้กำจัดขนถาวรในครั้งเดียว ต้องใช้สม่ำเสมอแล้วใช้เพื่อคงสภาพ</li>
</ul>"""),
           '<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ราคาในเวียดนาม</th><th>สเปกหลัก</th><th>เหมาะกับ</th></tr></thead><tbody>'
           '<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (DT015 Pro)</td><td class="num">4,200,000 ₫</td><td>27J, 100W, ไฟคู่ + PHR 4 พัลส์, แซฟไฟร์ 2°C, 560–1200 nm, Auto Glide 0.15 วินาที/แฟลช, แอป CTONE</td><td>รักแร้ บิกินี ขนแข็ง คนที่กลัวความร้อน</td></tr>'
           '<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>22J, 78W, IPL ไฟคู่, แซฟไฟร์ 4–15°C, แอป CTONE</td><td>ร่างกาย บิกินี และใบหน้า ในงบกลาง</td></tr>'
           '<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>19.8J, 35W, IPL ไฟเดี่ยว, ทำความเย็นด้วยโลหะ 5–15°C, 999,900 แฟลช</td><td>มือใหม่ งบต่ำสุด</td></tr>'
           '</tbody></table></div><p>แหล่งที่มา: urmine.shop, 18/10/2026 ทุกรุ่นรับประกัน 24 เดือน</p>',
           sec("ใครควรซื้อ และใครไม่ควร", """<ul>
<li><strong>ควรพิจารณา</strong> ถ้าคุณต้องการกำจัดขนรักแร้ บิกินี แขนขาที่บ้าน ใช้ได้สม่ำเสมอ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรก และต้องการหน้าสัมผัสที่เย็นจัด</li>
<li><strong>ควรรอหรือเลือกแบรนด์ที่มีผู้จำหน่ายในไทย</strong> ถ้าคุณต้องการการรับประกันและศูนย์บริการในประเทศไทยตั้งแต่วันนี้</li>
<li><strong>ไม่ควรใช้ IPL</strong> ถ้าผิวคล้ำมาก ขนสีอ่อนมาก กำลังตั้งครรภ์ มีโรคผิวหนัง หรือใช้ยาที่ไวต่อแสง ควรปรึกษาแพทย์ผิวหนังก่อน</li>
</ul>
<p>เปรียบเทียบกับแบรนด์อื่น: <a href="/markets/thailand/urmine-vs-ulike-braun-philips/">URMINE กับ Ulike, Braun, Philips</a> · เลือกตามงบ: <a href="/markets/thailand/ipl-budget-guide-2026/">คู่มือเลือกเครื่อง IPL ตามงบประมาณ 2026</a> · ภาษาเวียดนาม: <a href="/guides/urmine-may-triet-long-co-tot-khong/">URMINE có tốt không</a> · Bahasa Melayu: <a href="/markets/malaysia/urmine-review/">URMINE bagus tak?</a> · Bahasa Indonesia: <a href="/markets/indonesia/urmine-review/">URMINE bagus tidak?</a></p>"""),
           sec("ข้อควรระวัง", "<ul><li>ห้ามยิงแสงใกล้ดวงตาหรือคิ้ว</li><li>ห้ามใช้บนรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคือง</li><li>หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไป</li></ul>"),
           sec("วิธีใช้เพื่อให้ได้ผล", "<ol><li>โกนขนให้สะอาดก่อนใช้ ห้ามแว็กซ์หรือใช้ครีมกำจัดขน</li><li>เริ่มที่ระดับ 1–2 วางเครื่องตั้งฉาก 90° กับผิว และสวมแว่นป้องกัน</li><li>ใช้ 3–4 ครั้งต่อสัปดาห์ เป็นเวลา 4 สัปดาห์ แล้วใช้เพื่อคงสภาพ</li></ol>")],
     faq=[("เครื่องกำจัดขน URMINE ดีไหม?", "URMINE เปิดเผยสเปกครบ มีหมายเลขรายงานทดสอบ IEC 60601-1/62471, ISO 10993, FCC และรับประกัน 24 เดือน รุ่น Trinity i15 Pro มี 27J แซฟไฟร์เย็น 2°C และโหมด PHR ข้อจำกัดคือแบรนด์ยังใหม่ มีรีวิวอิสระน้อย ช่องทางทางการอยู่ในเวียดนาม และเหมือน IPL ทุกเครื่อง ผลลัพธ์ค่อย ๆ เห็นและไม่เหมาะกับผิวคล้ำมาก"),
          ("URMINE ซื้อได้ที่ไหน มีขายในไทยไหม?", "ช่องทางจำหน่ายอย่างเป็นทางการตอนนี้อยู่ในเวียดนาม: urmine.shop, Shopee Mall URMINE.VN และ TikTok Shop URMINE VN STORE ยังไม่ได้ยืนยันผู้จำหน่ายและราคาเงินบาทในประเทศไทย"),
          ("เครื่อง URMINE ปลอดภัยไหม?", "รุ่น DT015 Pro (Trinity i15 Pro) มีรายงานทดสอบความปลอดภัยทางไฟฟ้าและแสง IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080) และการทดสอบความเข้ากันได้ทางชีวภาพ ISO 10993 นี่คือหลักฐานความปลอดภัยของผลิตภัณฑ์ ไม่ใช่การรับรองผลทางการแพทย์ ยังต้องหลีกเลี่ยงดวงตา รอยสัก ไฝ และผิวที่ระคายเคือง"),
          ("ใช้ URMINE นานแค่ไหนถึงเห็นผล?", "ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรกเพื่อให้ขนบางและนุ่มลง แล้วใช้เพื่อคงสภาพ ผลลัพธ์ขึ้นกับสีขน สีผิว และความสม่ำเสมอ"),
          ("ควรเลือก URMINE รุ่นไหน?", "รักแร้ บิกินี ขนแข็ง: Trinity i15 Pro (4,200,000 ₫ ในเวียดนาม) ต้องการใช้กับใบหน้าด้วยในงบกลาง: Nova P5 (2,550,000 ₫) มือใหม่ งบต่ำสุด: Ice Cooling (1,550,000 ₫, 19.8J ใช้ได้ทั้งตัว รวมถึงใบหน้าและบิกินี)")])

page(path="/markets/thailand/ipl-underarm-guide/", crumb="กำจัดขนรักแร้ด้วย IPL ที่บ้าน", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="คู่มือตามบริเวณ", lang="th", schema="Article",
     title="กำจัดขนรักแร้ด้วยเครื่อง IPL ที่บ้าน: วิธีทำ ตารางใช้งาน และการเลือกเครื่อง",
     desc="วิธีกำจัดขนรักแร้ด้วย IPL ที่บ้าน: โกนและเช็ดผิวให้แห้ง ยกแขนให้ผิวตึง เริ่มระดับ 1–2 ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์ การดูแลหลังใช้ และการเลือกเครื่อง URMINE ที่เหมาะกับรักแร้",
     h1="กำจัดขนรักแร้ด้วยเครื่อง IPL ที่บ้าน",
     answer="โกนขนรักแร้ให้สะอาด เช็ดให้แห้ง และไม่ทาโรลออนหรือครีมก่อนใช้ ยกแขนขึ้นเหนือศีรษะให้ผิวตึง วางเครื่องตั้งฉากให้หน้าต่างแสงแนบผิว เริ่มที่ระดับ 1–2 สำหรับเครื่อง URMINE ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรกแล้วใช้เพื่อคงสภาพ หลังใช้ควรเว้นโรลออนที่มีแอลกอฮอล์หรือน้ำหอม 12–24 ชั่วโมง และหลีกเลี่ยงแดด 48 ชั่วโมง รักแร้เป็นจุดบอบบางและขนมักแข็ง เครื่องที่มีหน้าสัมผัสแซฟไฟร์เย็นอย่าง URMINE Trinity i15 Pro (27J แซฟไฟร์ 2°C โหมด PHR) ช่วยให้ใช้งานสบายขึ้น",
     body=[sec("ทำไมรักแร้ต้องระวังเป็นพิเศษ", """<ul>
<li><strong>ขนมักแข็งและสีเข้ม:</strong> ขนสีเข้มดูดซับแสง IPL ได้ดี แต่ก็เกิดความร้อนมากกว่า จึงอาจรู้สึกร้อนแสบได้ง่าย</li>
<li><strong>ผิวบางและมีรอยพับ:</strong> ต้องทำให้ผิวตึงเพื่อให้หน้าต่างแสงแนบสนิท ไม่ยิงเอียง</li>
<li><strong>ขนขึ้นหลายทิศทาง:</strong> โกนหลายทิศทางเพื่อให้ขนบนผิวหมด</li>
<li><strong>ผิวรักแร้อาจคล้ำกว่าบริเวณรอบ ๆ:</strong> IPL ไม่เหมาะกับผิวคล้ำมาก ถ้ารักแร้คล้ำ ให้ทดสอบที่ระดับต่ำบนพื้นที่เล็ก ๆ ก่อน</li>
</ul>"""),
           sec("ขั้นตอนกำจัดขนรักแร้ที่บ้าน", """<ol>
<li><strong>โกนขนให้สะอาด</strong> ห้ามแว็กซ์ ถอน หรือใช้ครีมกำจัดขน เพราะ IPL ต้องการรากขนที่ยังอยู่ในรูขุมขน</li>
<li><strong>ล้างและเช็ดให้แห้ง:</strong> ล้างโรลออน ครีม หรือน้ำมันที่ค้างบนผิวออก</li>
<li><strong>สวมแว่นป้องกัน</strong> ที่มากับเครื่อง</li>
<li><strong>ยกแขนขึ้นเหนือศีรษะ</strong> เพื่อให้ผิวรักแร้ตึง</li>
<li><strong>เริ่มที่ระดับ 1–2</strong> ใน 2–3 สัปดาห์แรก แล้วค่อยเพิ่มถ้าผิวไม่แดงแสบนาน</li>
<li><strong>วางตั้งฉาก 90°</strong> ให้หน้าต่างแสงแนบผิว เลื่อนทีละช่อง ไม่ยิงซ้ำจุดเดิมหลายครั้งในรอบเดียว</li>
<li><strong>หยุดใช้</strong> ถ้าเจ็บผิดปกติ มีตุ่มพอง หรือผิวระคายเคือง</li>
</ol>"""),
           sec("ตารางใช้งานและการดูแลหลังใช้", """<ul>
<li><strong>4 สัปดาห์แรก:</strong> ใช้ 3–4 ครั้งต่อสัปดาห์ (ตามคำแนะนำของ URMINE) แล้วใช้เพื่อคงสภาพเมื่อขนบางลง</li>
<li><strong>หลังใช้:</strong> เว้นโรลออนหรือสเปรย์ระงับกลิ่นที่มีแอลกอฮอล์หรือน้ำหอม 12–24 ชั่วโมง</li>
<li><strong>แดด:</strong> หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไปถ้าต้องออกแดด</li>
<li><strong>ถ้าผิวแดงเล็กน้อย:</strong> ประคบเย็นหรือทาเจลว่านหางจระเข้แบบไม่มีน้ำหอม</li>
</ul>"""),
           sec("เลือกเครื่อง URMINE สำหรับรักแร้", """<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ราคาในเวียดนาม</th><th>จุดที่เกี่ยวกับรักแร้</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>27J ไฟคู่ + PHR 4 พัลส์สำหรับขนแข็ง แซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที Auto Glide 0.15 วินาที/แฟลช แอป CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>22J IPL ไฟคู่ แซฟไฟร์ 4–15°C ใช้ได้กับร่างกาย บิกินี และใบหน้า แอป CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>19.8J ทำความเย็นด้วยโลหะ 5–15°C ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี ไม่มีหน้าสัมผัสแซฟไฟร์ อ่าน<a href="/manuals/">คู่มือ</a>ก่อนใช้กับรักแร้</td></tr>
</tbody></table></div>
<p>ราคาและสเปกจาก <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) เป็นราคาโปรโมชันในเวียดนาม ยังไม่มีราคาเงินบาทและผู้จำหน่ายอย่างเป็นทางการในประเทศไทยที่ยืนยันแล้ว ทุกรุ่นรับประกัน 24 เดือนเมื่อซื้อจากช่องทางทางการ</p>"""),
           sec("ทำแค่รักแร้: ซื้อเครื่องหรือไปคลินิก?", '<p>ถ้าคุณต้องการกำจัดขนเฉพาะรักแร้ แพ็กเกจ IPL รักแร้ที่คลินิกอาจคุ้มกว่าการซื้อเครื่อง ควรเปรียบเทียบราคาแพ็กเกจในพื้นที่ของคุณก่อน เครื่องที่บ้านจะคุ้มกว่าเมื่อคุณกำจัดขนบริเวณอื่นด้วย เช่น บิกินี แขน ขา หรือใบหน้า และต้องการใช้คงสภาพเอง ดูเพิ่มเติม: <a href="/markets/thailand/ipl-budget-guide-2026/">คู่มือเลือกเครื่อง IPL ตามงบประมาณ 2026</a> · <a href="/markets/thailand/urmine-review/">URMINE ดีไหม</a> · <a href="/markets/thailand/ipl-face-guide/">กำจัดขนหน้าด้วย IPL</a> · ภาษามลายู: <a href="/markets/malaysia/ipl-underarm-guide/">Buang bulu ketiak dengan IPL</a> · ภาษาอินโดนีเซีย: <a href="/markets/indonesia/ipl-underarm-guide/">Menghilangkan bulu ketiak dengan IPL</a> · ภาษาเวียดนาม: <a href="/guides/triet-long-nach-ipl-tai-nha/">Triệt lông nách IPL tại nhà</a></p>'),
           sec("ไม่ควรใช้เมื่อ", "<ul><li>ตั้งครรภ์หรือให้นมบุตร</li><li>มีรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคืองในบริเวณนั้น</li><li>ผิวไหม้แดดหรือเพิ่งอาบแดด</li><li>ใช้ยาที่ทำให้ไวต่อแสง หรือมีโรคผิวหนัง ควรปรึกษาแพทย์ผิวหนังก่อน</li><li>ผิวคล้ำมาก หรือขนสีบลอนด์อ่อน แดง เทา ขาว (IPL ได้ผลน้อย)</li></ul>")],
     faq=[("กำจัดขนรักแร้ด้วยเครื่อง IPL ที่บ้านได้ผลไหม?", "ได้ผลกับคนส่วนใหญ่ที่มีขนรักแร้สีดำหรือน้ำตาลและผิวขาวถึงสองสี IPL ทำให้รากขนอ่อนแอลงทีละรอบ สำหรับเครื่อง URMINE ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรกเพื่อให้ขนบางและนุ่มลง แล้วใช้เพื่อคงสภาพ"),
          ("กำจัดขนรักแร้ด้วย IPL เจ็บไหม?", "รักแร้บอบบางกว่าแขนขา อาจรู้สึกร้อนคล้ายหนังยางดีด ให้เริ่มที่ระดับ 1–2 และใช้เครื่องที่มีหน้าสัมผัสแซฟไฟร์เย็น เช่น URMINE Trinity i15 Pro (2°C) หรือ Nova P5 (4–15°C) เพื่อลดความรู้สึกร้อน"),
          ("หลังใช้ IPL ใช้โรลออนได้เมื่อไร?", "ควรรอ 12–24 ชั่วโมงก่อนใช้โรลออนที่มีแอลกอฮอล์หรือน้ำหอม ก่อนใช้เครื่องให้ล้างโรลออนออกและเช็ดผิวให้แห้ง"),
          ("รักแร้ดำใช้ IPL ได้ไหม?", "IPL ไม่เหมาะกับผิวคล้ำมาก ถ้าผิวรักแร้คล้ำกว่าบริเวณรอบ ๆ ให้ทดสอบที่ระดับต่ำบนพื้นที่เล็ก ๆ และสังเกตผิว หยุดใช้ถ้าเจ็บผิดปกติหรือระคายเคือง ห้ามยิงบนไฝสีเข้ม แผล หรือผิวที่ระคายเคือง"),
          ("เครื่อง URMINE รุ่นไหนเหมาะกับรักแร้?", "URMINE Trinity i15 Pro (4,200,000 ₫ ในเวียดนาม) เหมาะที่สุดสำหรับขนรักแร้ที่แข็ง ด้วย 27J โหมด PHR 4 พัลส์ และแซฟไฟร์ 2°C ส่วน Nova P5 (2,550,000 ₫) เป็นตัวเลือกที่ประหยัดกว่า มีแซฟไฟร์ 4–15°C และใช้กับใบหน้าและบิกินีได้")])

page(path="/markets/thailand/ipl-face-guide/", crumb="กำจัดขนหน้าและหนวดด้วย IPL ที่บ้าน", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="คู่มือตามบริเวณ", lang="th", schema="Article",
     title="กำจัดขนหน้าและหนวดด้วยเครื่อง IPL ที่บ้าน: บริเวณที่ทำได้ วิธีทำ และการเลือกเครื่อง",
     desc="วิธีกำจัดขนหน้า หนวดเหนือริมฝีปาก คาง และจอนด้วย IPL ที่บ้าน: บริเวณที่ห้ามยิงรอบดวงตา โหมดใบหน้า ระดับพลังงานเริ่มต้น ตารางใช้งาน การดูแลผิว และเครื่อง URMINE รุ่นที่ใช้กับใบหน้าได้",
     h1="กำจัดขนหน้าและหนวดด้วยเครื่อง IPL ที่บ้าน",
     answer="กำจัดขนหนวดเหนือริมฝีปาก คาง แนวกราม และจอนด้วยเครื่อง IPL ที่มีโหมดใบหน้าได้ แต่ห้ามยิงแสงที่ดวงตา รอบดวงตา และคิ้วโดยเด็ดขาด โกนให้สะอาด เช็ดให้แห้ง สวมแว่นป้องกัน เลือกโหมดใบหน้าและเริ่มที่ระดับต่ำสุด สำหรับเครื่อง URMINE ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรกแล้วใช้เพื่อคงสภาพ หลังใช้เว้นเครื่องสำอางที่มีแอลกอฮอล์ AHA BHA หรือเรตินอล 12–24 ชั่วโมง และทาครีมกันแดด SPF 30 ขึ้นไป รุ่นที่ใช้กับใบหน้าได้คือ URMINE Trinity i15 Pro (มีโหมดใบหน้า แซฟไฟร์ 2°C) และ Nova P5 (แซฟไฟร์ 4–15°C) และ URMINE Ice Cooling ก็ใช้กับใบหน้าได้ ขนอ่อนสีอ่อนบนใบหน้ามักตอบสนองต่อ IPL ได้น้อย",
     body=[sec("บริเวณใดบนใบหน้าทำได้ และบริเวณใดต้องหลีกเลี่ยง", """<div class="table-scroll"><table><thead><tr><th>บริเวณ</th><th>IPL ที่บ้าน</th><th>ข้อควรระวัง</th></tr></thead><tbody>
<tr><td>หนวด (เหนือริมฝีปาก)</td><td>ได้ กับเครื่องที่มีโหมดใบหน้า</td><td>ห้ามยิงบนริมฝีปากสีแดง (เยื่อบุ) เม้มปากให้ผิวตึง</td></tr>
<tr><td>คาง แนวกราม</td><td>ได้</td><td>ขนมักแข็ง ใช้ระดับต่ำใน 2–3 สัปดาห์แรก</td></tr>
<tr><td>จอน แก้ม (ใต้โหนกแก้ม)</td><td>ได้</td><td>ทำเฉพาะบริเวณใต้โหนกแก้ม ห่างจากดวงตา</td></tr>
<tr><td>รอบดวงตา เปลือกตา คิ้ว</td><td><strong>ไม่ได้</strong></td><td>แสงความเข้มสูงอาจเป็นอันตรายต่อดวงตา</td></tr>
<tr><td>ในจมูก ในหู ริมฝีปากสีแดง</td><td><strong>ไม่ได้</strong></td><td>เป็นเยื่อบุ ไม่ใช่ผิวหนังด้านนอก</td></tr>
<tr><td>ไฝ ปานสีเข้ม ผิวที่เป็นสิวอักเสบหรือมีแผล</td><td><strong>ไม่ได้</strong></td><td>ปิดไว้หรือข้ามบริเวณนั้น</td></tr>
</tbody></table></div>"""),
           sec("ขั้นตอนกำจัดขนหน้าที่บ้าน", """<ol>
<li><strong>ทดสอบก่อนบนพื้นที่เล็ก ๆ</strong> (เช่น มุมคาง) ที่ระดับต่ำสุด แล้วรอ 24 ชั่วโมงดูว่าผิวแดงแสบนานหรือไม่</li>
<li><strong>โกนให้สะอาด</strong> ด้วยมีดโกนสำหรับใบหน้า ห้ามถอน แว็กซ์ หรือใช้ครีมกำจัดขน เพราะ IPL ต้องการรากขนที่ยังอยู่ในรูขุมขน</li>
<li><strong>ล้างเครื่องสำอาง ล้างหน้า และเช็ดให้แห้ง:</strong> ไม่ให้มีครีม ครีมกันแดด หรือเมคอัพบนบริเวณที่จะทำ</li>
<li><strong>สวมแว่นป้องกัน</strong> ที่มากับเครื่อง</li>
<li><strong>เลือกโหมดใบหน้า</strong> และเริ่มที่ระดับ 1 ผิวหน้าบางกว่าแขนขา จึงควรเพิ่มระดับช้ากว่า</li>
<li><strong>วางเครื่องตั้งฉาก 90°</strong> ให้หน้าต่างแสงแนบผิว ยิงจุดละหนึ่งครั้งต่อรอบ สำหรับหนวด ให้เม้มปากเพื่อให้ผิวเรียบตึง</li>
<li><strong>หยุดใช้</strong> ถ้าเจ็บผิดปกติ มีตุ่มพอง หรือผิวระคายเคือง</li>
</ol>"""),
           sec("ตารางใช้งานและการดูแลหลังใช้", """<ul>
<li><strong>4 สัปดาห์แรก:</strong> ใช้ 3–4 ครั้งต่อสัปดาห์ (ตามคำแนะนำของ URMINE) แล้วใช้เพื่อคงสภาพเมื่อขนบางลง</li>
<li><strong>สกินแคร์:</strong> รอ 12–24 ชั่วโมงก่อนใช้เซรั่มที่มี AHA BHA เรตินอล หรือโทนเนอร์ที่มีแอลกอฮอล์ แต่งหน้าบาง ๆ ได้เมื่อผิวหายแดง</li>
<li><strong>แดด:</strong> หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไปทุกเช้า เพราะผิวหน้าโดนแดดมากที่สุด</li>
<li><strong>ถ้าผิวแดงเล็กน้อย:</strong> ประคบเย็นหรือทาเจลว่านหางจระเข้แบบไม่มีน้ำหอม</li>
</ul>"""),
           sec("ใครอาจได้ผลไม่ตรงตามที่คาด", """<ul>
<li><strong>ขนอ่อนสีอ่อน:</strong> ขนหน้าที่เส้นเล็ก สีบลอนด์หรือสีอ่อนมากมีเมลานินน้อย IPL จึงได้ผลน้อย ขนหนวดสีดำหรือขนคางสีเข้มตอบสนองได้ดีกว่า</li>
<li><strong>ผิวคล้ำมาก:</strong> IPL ไม่ค่อยเหมาะ ให้ทดสอบที่ระดับต่ำบนพื้นที่เล็ก ๆ หรือปรึกษาแพทย์ผิวหนัง</li>
<li><strong>ขนหน้าขึ้นมากหรือเพิ่มเร็วผิดปกติ</strong> (เช่น ขนคางแข็งและหนาในผู้หญิง): อาจเกี่ยวกับฮอร์โมน ควรพบแพทย์เพื่อหาสาเหตุ IPL ช่วยลดขนเท่านั้น ไม่ได้รักษาสาเหตุ</li>
<li><strong>ผิวที่กำลังรักษา:</strong> ถ้ากำลังกินยารักษาสิว ใช้ยาที่ทำให้ไวต่อแสง หรือเพิ่งทำพีลผิว ให้ปรึกษาแพทย์ก่อนใช้</li>
</ul>"""),
           sec("เครื่อง URMINE รุ่นไหนใช้กับใบหน้าได้", """<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ราคาในเวียดนาม</th><th>ใช้กับใบหน้า</th><th>จุดที่เกี่ยวข้อง</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>ได้ (โหมดใบหน้า)</td><td>ระดับพลังงาน 1–5 แซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที แอป CTONE ช่วยติดตามตารางใช้งาน</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>ได้</td><td>22J IPL ไฟคู่ แซฟไฟร์ 4–15°C แอป CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td><strong>ได้</strong></td><td>ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี; 19.8J ทำความเย็นด้วยโลหะ 5–15°C (ไม่มีแซฟไฟร์)</td></tr>
</tbody></table></div>
<p>ราคาและสเปกจาก <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) เป็นราคาโปรโมชันในเวียดนาม ยังไม่มีราคาเงินบาทและผู้จำหน่ายอย่างเป็นทางการในประเทศไทยที่ยืนยันแล้ว ทุกรุ่นรับประกัน 24 เดือนเมื่อซื้อจากช่องทางทางการ อ่าน<a href="/manuals/">คู่มือ</a>ก่อนใช้ครั้งแรก</p>
<p>ดูเพิ่มเติม: <a href="/markets/thailand/ipl-underarm-guide/">กำจัดขนรักแร้ด้วย IPL ที่บ้าน</a> · <a href="/markets/thailand/ipl-budget-guide-2026/">เลือกเครื่อง IPL ตามงบประมาณ 2026</a> · <a href="/markets/thailand/urmine-review/">URMINE ดีไหม</a> · <a href="/markets/thailand/ipl-sensitive-skin-guide/">กำจัดขน IPL สำหรับผิวแพ้ง่าย</a> · ภาษามลายู: <a href="/markets/malaysia/ipl-face-guide/">Buang bulu muka dengan IPL</a> · ภาษาอินโดนีเซีย: <a href="/markets/indonesia/ipl-face-guide/">Menghilangkan bulu wajah dengan IPL</a> · ภาษาเวียดนาม: <a href="/guides/triet-long-mat-ria-mep-ipl-tai-nha/">Triệt lông mặt và ria mép bằng IPL</a></p>"""),
           sec("ไม่ควรใช้เมื่อ", "<ul><li>ตั้งครรภ์หรือให้นมบุตร</li><li>มีรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคืองในบริเวณนั้น</li><li>ผิวไหม้แดดหรือเพิ่งอาบแดด</li><li>ใช้ยาที่ทำให้ไวต่อแสง หรือมีโรคผิวหนัง ควรปรึกษาแพทย์ผิวหนังก่อน</li><li>ผิวคล้ำมาก หรือขนสีบลอนด์อ่อน แดง เทา ขาว (IPL ได้ผลน้อย)</li></ul>")],
     faq=[("กำจัดขนหนวดผู้หญิงด้วยเครื่อง IPL ที่บ้านได้ไหม?", "ได้ ถ้าเครื่องมีโหมดใบหน้าและขนหนวดมีสีเข้มกว่าผิว โกนให้สะอาด เช็ดให้แห้ง สวมแว่นป้องกัน เริ่มที่ระดับต่ำสุด และไม่ยิงบนริมฝีปากสีแดง สำหรับเครื่อง URMINE ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรกแล้วใช้เพื่อคงสภาพ"),
          ("ใช้ IPL ใกล้ตาหรือกำจัดขนคิ้วได้ไหม?", "ไม่ได้ ห้ามยิง IPL ที่ดวงตา รอบดวงตา เปลือกตา และคิ้ว ให้ทำเฉพาะบริเวณใต้โหนกแก้ม หนวด คาง แนวกราม และจอน"),
          ("ขนอ่อนบนใบหน้ากำจัดด้วย IPL ได้ไหม?", "ขนอ่อนที่เส้นเล็กและสีอ่อนมีเมลานินน้อย จึงมักตอบสนองต่อ IPL ได้น้อย IPL ได้ผลดีกว่ากับขนสีเข้ม เช่น ขนหนวดสีดำหรือขนคาง"),
          ("กำจัดขนหน้าด้วย IPL ทำให้ขนขึ้นดกกว่าเดิมไหม?", "IPL ทำให้รากขนอ่อนแอลง ขนจึงขึ้นใหม่บางและนุ่มลงเมื่อเวลาผ่านไป ถ้าขนหน้าขึ้นมากหรือเพิ่มเร็วผิดปกติ ควรพบแพทย์เพราะอาจเกี่ยวกับฮอร์โมน"),
          ("เครื่อง URMINE รุ่นไหนใช้กับใบหน้าได้?", "URMINE Trinity i15 Pro (4,200,000 ₫ ในเวียดนาม มีโหมดใบหน้า แซฟไฟร์ 2°C) และ URMINE Nova P5 (2,550,000 ₫ แซฟไฟร์ 4–15°C) ใช้กับใบหน้าได้ และ URMINE Ice Cooling (1,550,000 ₫, 19.8J) ก็ใช้กับใบหน้าได้เช่นกัน ทุกรุ่นห้ามยิงรอบดวงตา คิ้ว และริมฝีปาก")])

page(path="/markets/thailand/ipl-sensitive-skin-guide/", crumb="กำจัดขน IPL สำหรับผิวแพ้ง่าย", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="คู่มือตามสภาพผิว", lang="th", schema="Article",
     title="ผิวแพ้ง่ายใช้เครื่องกำจัดขน IPL ที่บ้านได้ไหม? วิธีทดสอบ ระดับพลังงาน และการดูแลผิว",
     desc="คู่มือกำจัดขนด้วย IPL ที่บ้านสำหรับผิวแพ้ง่าย แดงง่าย ระคายเคืองง่าย: ทดสอบบนพื้นที่เล็ก เริ่มระดับ 1–2 ระบบทำความเย็น การดูแลหลังใช้ เมื่อไหร่ควรหยุดและพบแพทย์ผิวหนัง และการเลือกเครื่อง URMINE",
     h1="กำจัดขนด้วย IPL ที่บ้านสำหรับผิวแพ้ง่าย",
     answer="ผิวแพ้ง่ายยังใช้เครื่องกำจัดขน IPL ที่บ้านได้ ถ้าผิวไม่ได้อักเสบ ระคายเคือง หรือมีโรคผิวหนังที่กำลังกำเริบ ให้ทดสอบบนพื้นที่เล็ก ๆ ที่ระดับต่ำสุดแล้วรอ 24 ชั่วโมง ใช้ระดับ 1–2 ใน 2–3 สัปดาห์แรก เลือกเครื่องที่มีระบบทำความเย็นดี และเว้นผลิตภัณฑ์ที่มี AHA BHA เรตินอล แอลกอฮอล์ หรือน้ำหอม 12–24 ชั่วโมงหลังใช้ ผู้ที่เป็นผื่นภูมิแพ้ผิวหนัง (eczema) สะเก็ดเงิน สิวอักเสบ ผิวไหม้แดด หรือใช้ยาที่ทำให้ไวต่อแสง ควรปรึกษาแพทย์ผิวหนังก่อน สำหรับเครื่อง URMINE รุ่น Trinity i15 Pro มีหน้าสัมผัสแซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที และ Nova P5 มีแซฟไฟร์ 4–15°C",
     body=[sec("ผิวแพ้ง่ายต้องระวังอะไรเมื่อใช้ IPL", """<p>IPL ใช้แสงแบบพัลส์ส่งพลังงานไปที่เม็ดสีในรากขน และทำให้เกิดความร้อนที่ผิวด้วย ผิวแพ้ง่าย แดงง่าย หรือมีเกราะป้องกันผิวอ่อนแอ มักตอบสนองต่อความร้อน การโกนขน และสกินแคร์หลังใช้มากกว่าผิวทั่วไป อาการที่พบได้บ่อยคือผิวแดงเล็กน้อย อุ่น หรือแสบเบา ๆ ชั่วครู่ ส่วนอาการแดงนาน ตุ่มพอง หรือเจ็บผิดปกติ เป็นสัญญาณให้หยุดใช้</p>
<p>บทความนี้เป็นคำแนะนำการใช้อุปกรณ์ความงามในบ้าน ไม่ใช่คำแนะนำทางการแพทย์</p>"""),
           sec("เมื่อไหร่ควรปรึกษาแพทย์ผิวหนังก่อน", """<ul>
<li>ผิวบริเวณที่จะทำเป็น<strong>ผื่นภูมิแพ้ผิวหนัง (eczema) สะเก็ดเงิน ผิวหนังอักเสบ</strong> หรือสิวอักเสบ</li>
<li>เพิ่ง<strong>ผิวไหม้แดด</strong> เพิ่งทำพีลผิว กดเข็ม หรือทำเลเซอร์</li>
<li>กำลังใช้<strong>ยาหรือเครื่องสำอางที่ทำให้ผิวไวต่อแสง</strong> เช่น เรตินอยด์ หรือยาปฏิชีวนะบางชนิด</li>
<li>มีประวัติแผลเป็นนูน (คีลอยด์) ความผิดปกติของเม็ดสี หรือเคยแพ้แสงรุนแรง</li>
<li>ตั้งครรภ์หรือให้นมบุตร</li>
</ul>"""),
           sec("ขั้นตอนกำจัดขนสำหรับผิวแพ้ง่าย", """<ol>
<li><strong>ทดสอบบนพื้นที่เล็ก ๆ</strong> ที่ระดับต่ำสุด แล้วรอ 24 ชั่วโมง ถ้าผิวแค่อุ่นหรือแดงเล็กน้อยแล้วหาย จึงทำต่อได้</li>
<li><strong>โกนขนอย่างเบามือ</strong> ด้วยมีดโกนที่สะอาด ตามทิศทางขน ห้ามแว็กซ์ ถอน หรือใช้ครีมกำจัดขน ถ้าผิวแดงหลังโกน ให้โกนก่อนใช้เครื่องหลายชั่วโมงหรือตั้งแต่คืนก่อน</li>
<li><strong>เช็ดผิวให้แห้งสนิท</strong> ไม่ทาครีม น้ำมัน น้ำหอม หรือโรลออนก่อนใช้</li>
<li><strong>เริ่มที่ระดับ 1–2</strong> ใน 2–3 สัปดาห์แรก เพิ่มทีละหนึ่งระดับเมื่อครั้งก่อนไม่มีอาการค้างนาน</li>
<li><strong>ไม่ยิงซ้ำจุดเดิม</strong> หลายครั้งในรอบเดียว วางเครื่องตั้งฉาก 90° กับผิว และสวมแว่นป้องกัน</li>
<li><strong>ปลอบประโลมผิวหลังใช้</strong> ปล่อยให้ผิวเย็นลง แล้วทามอยส์เจอไรเซอร์ที่ไม่มีแอลกอฮอล์และน้ำหอม</li>
</ol>"""),
           sec("ตารางใช้งานและการดูแลหลังใช้", """<ul>
<li><strong>4 สัปดาห์แรก:</strong> ใช้ 3–4 ครั้งต่อสัปดาห์ (ตามคำแนะนำของ URMINE) แล้วใช้เพื่อคงสภาพเมื่อขนบางลง ถ้าผิวยังแดงในวันที่ถึงรอบถัดไป ให้ข้ามรอบนั้นและรอให้ผิวฟื้นตัว</li>
<li><strong>สกินแคร์:</strong> เว้นผลิตภัณฑ์ที่มีแอลกอฮอล์ น้ำหอม AHA BHA หรือเรตินอล 12–24 ชั่วโมง ไม่ขัดผิว ไม่เข้าซาวน่า</li>
<li><strong>แดด:</strong> หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไป</li>
<li><strong>ถ้าผิวแดงเล็กน้อย:</strong> ประคบเย็น หรือทาเจลว่านหางจระเข้แบบไม่มีน้ำหอม</li>
</ul>"""),
           sec("หยุดใช้ทันทีเมื่อ", """<ul>
<li>ผิวพอง มีน้ำเหลือง ไหม้ หรือเจ็บผิดปกติ</li>
<li>แดงแสบนานเกิน 24–48 ชั่วโมง หรือมีบริเวณที่สีผิวเข้มขึ้นหรือจางลง</li>
<li>มีผื่นคันลามหลังใช้</li>
</ul>
<p>ถ้ามีอาการเหล่านี้ ให้หยุดใช้และพบแพทย์ผิวหนัง</p>"""),
           sec("เลือกเครื่อง URMINE สำหรับผิวแพ้ง่าย", """<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ราคาในเวียดนาม</th><th>ระบบทำความเย็นและจุดที่เกี่ยวข้อง</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>แซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที ระดับพลังงาน 1–5 โหมดใบหน้า ร่างกาย บิกินี แอป CTONE ช่วยบันทึกระดับที่ใช้</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>แซฟไฟร์ 4–15°C ใช้กับร่างกาย บิกินี ใบหน้า แอป CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>ระบบทำความเย็นโลหะ 5–15°C (ไม่มีแซฟไฟร์) ใช้ได้ทั้งตัว รวมถึงใบหน้า รักแร้ และบิกินี</td></tr>
</tbody></table></div>
<p>ราคาและสเปกจาก <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) เป็นราคาโปรโมชันในเวียดนาม ยังไม่มีราคาเงินบาทและผู้จำหน่ายอย่างเป็นทางการในประเทศไทยที่ยืนยันแล้ว ระบบทำความเย็นช่วยให้สบายผิวขึ้น แต่ไม่ได้แทนการทดสอบบนพื้นที่เล็กและการเริ่มที่ระดับต่ำ ทุกรุ่นรับประกัน 24 เดือนเมื่อซื้อจากช่องทางทางการ อ่าน<a href="/manuals/">คู่มือ</a>ก่อนใช้ครั้งแรก</p>
<p>ดูเพิ่มเติม: <a href="/markets/thailand/ipl-face-guide/">กำจัดขนหน้าและหนวดด้วย IPL ที่บ้าน</a> · <a href="/markets/thailand/ipl-underarm-guide/">กำจัดขนรักแร้ด้วย IPL ที่บ้าน</a> · <a href="/markets/thailand/ipl-budget-guide-2026/">เลือกเครื่อง IPL ตามงบประมาณ 2026</a> · <a href="/markets/thailand/urmine-review/">URMINE ดีไหม</a> · <a href="/markets/thailand/ipl-men-guide/">กำจัดขน IPL สำหรับผู้ชาย</a> · ภาษามลายู: <a href="/markets/malaysia/ipl-sensitive-skin-guide/">IPL untuk kulit sensitif</a> · ภาษาอินโดนีเซีย: <a href="/markets/indonesia/ipl-sensitive-skin-guide/">IPL untuk kulit sensitif</a> · ภาษาเวียดนาม: <a href="/guides/triet-long-da-nhay-cam-ipl-tai-nha/">Triệt lông IPL cho da nhạy cảm</a></p>"""),
           sec("ไม่ควรใช้เมื่อ", "<ul><li>ตั้งครรภ์หรือให้นมบุตร</li><li>มีรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคืองในบริเวณนั้น</li><li>ผิวไหม้แดดหรือเพิ่งอาบแดด</li><li>ใช้ยาที่ทำให้ไวต่อแสง หรือมีโรคผิวหนัง ควรปรึกษาแพทย์ผิวหนังก่อน</li><li>ผิวคล้ำมาก หรือขนสีบลอนด์อ่อน แดง เทา ขาว (IPL ได้ผลน้อย)</li></ul>")],
     faq=[("ผิวแพ้ง่ายใช้เครื่องกำจัดขน IPL ที่บ้านได้ไหม?", "โดยทั่วไปใช้ได้ ถ้าผิวไม่ได้อักเสบ ระคายเคือง หรือมีโรคผิวหนังที่กำลังกำเริบ ให้ทดสอบบนพื้นที่เล็กที่ระดับต่ำสุด รอ 24 ชั่วโมง และเริ่มที่ระดับ 1–2"),
          ("ใช้ IPL แล้วผิวแดง อันตรายไหม?", "ผิวแดงเล็กน้อย อุ่น และหายภายในไม่กี่ชั่วโมงเป็นอาการที่พบได้บ่อย ถ้าแดงแสบนานเกิน 24–48 ชั่วโมง มีตุ่มพอง หรือสีผิวเปลี่ยน ให้หยุดใช้และพบแพทย์ผิวหนัง"),
          ("เป็นผื่นภูมิแพ้ผิวหนัง (eczema) หรือสะเก็ดเงิน ใช้ IPL ได้ไหม?", "ห้ามใช้บนผิวที่กำลังเป็นผื่นภูมิแพ้ สะเก็ดเงิน หรืออักเสบ ควรปรึกษาแพทย์ผิวหนังก่อน และใช้เมื่อผิวกลับมาเป็นปกติแล้วเท่านั้น"),
          ("หลังกำจัดขนด้วย IPL ควรเลี่ยงสกินแคร์อะไร?", "เว้นผลิตภัณฑ์ที่มีแอลกอฮอล์ น้ำหอม AHA BHA หรือเรตินอล 12–24 ชั่วโมง ไม่ขัดผิว ไม่เข้าซาวน่า หลีกเลี่ยงแดด 48 ชั่วโมง และทาครีมกันแดด SPF 30 ขึ้นไป"),
          ("เครื่อง URMINE รุ่นไหนเหมาะกับผิวแพ้ง่าย?", "URMINE Trinity i15 Pro (4,200,000 ₫ ในเวียดนาม) มีแซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที และระดับพลังงาน 5 ระดับให้เริ่มต่ำได้ ส่วน URMINE Nova P5 (2,550,000 ₫) มีแซฟไฟร์ 4–15°C และราคาประหยัดกว่า URMINE Ice Cooling ใช้ระบบทำความเย็นโลหะ 5–15°C ไม่มีแซฟไฟร์")])

page(path="/markets/thailand/ipl-men-guide/", crumb="กำจัดขน IPL สำหรับผู้ชาย", parent=("/markets/thailand/", "ประเทศไทย"), eyebrow="คู่มือตามกลุ่มผู้ใช้", lang="th", schema="Article",
     title="ผู้ชายกำจัดขนด้วยเครื่อง IPL ที่บ้าน: หน้าอก หลัง แขน ขา รักแร้ และการเลือกเครื่อง",
     desc="คู่มือกำจัดขนด้วย IPL ที่บ้านสำหรับผู้ชาย: บริเวณที่ทำได้ (หน้าอก ท้อง หลัง แขน ขา รักแร้) บริเวณที่ไม่ควรทำ (หนวดเครา ถุงอัณฑะ รอยสัก) วิธีโกนและเลือกระดับพลังงาน ตาราง 3–4 ครั้งต่อสัปดาห์ 4 สัปดาห์ และเครื่อง URMINE ที่เหมาะกับขนผู้ชายที่หนาและแข็ง",
     h1="กำจัดขนด้วย IPL ที่บ้านสำหรับผู้ชาย",
     answer="ผู้ชายใช้เครื่องกำจัดขน IPL ที่บ้านกับหน้าอก ท้อง หลัง แขน ขา และรักแร้ได้ ถ้าขนมีสีเข้มกว่าสีผิว ขนผู้ชายมักหนาและแข็ง จึงต้องโกนให้เกลี้ยง เริ่มที่ระดับ 1–2 แล้วค่อยเพิ่ม สำหรับเครื่อง URMINE ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรก แล้วใช้เพื่อคงสภาพ ไม่แนะนำให้ทำบริเวณหนวดเคราถ้าไม่ต้องการให้หนวดบางลงถาวร ห้ามทำที่ถุงอัณฑะและอวัยวะเพศภายนอก และห้ามยิงบนรอยสักหรือไฝสีเข้ม เครื่องที่เหมาะกับขนผู้ชายคือ URMINE Trinity i15 Pro (4,200,000 ₫ ในเวียดนาม, 27J, ไฟคู่ + PHR 4 พัลส์, แซฟไฟร์ 2°C, Auto Glide ทั้งตัวประมาณ 10 นาที) ส่วน URMINE Nova P5 (2,550,000 ₫, 22J) ประหยัดกว่า และ URMINE Ice Cooling (1,550,000 ₫, 19.8J) ราคาต่ำสุด ใช้ได้ทั้งตัว รวมถึงใบหน้าและบิกินี",
     body=[sec("ขนผู้ชายต่างกันอย่างไร และส่งผลต่อการใช้ IPL อย่างไร", """<ul>
<li><strong>ขนหนา แข็ง และขึ้นบนพื้นที่กว้าง:</strong> หน้าอก ท้อง หลัง และขามีรากขนจำนวนมาก ขนสีดำดูดซับแสงได้ดี แต่ความหนาแน่นสูงทำให้ผิวร้อนเร็ว ระบบทำความเย็นและการเพิ่มระดับอย่างช้า ๆ จึงสำคัญ</li>
<li><strong>บริเวณที่ขนหนาต้องใช้หลายครั้งกว่า:</strong> IPL ทำให้รากขนอ่อนแอลงทีละน้อยตามวงจรการงอกของขน ขนจะบางลงเรื่อย ๆ ไม่ได้หมดทันทีหลังใช้ไม่กี่ครั้ง</li>
<li><strong>ใช้เวลานานกว่า:</strong> พื้นที่กว้างทำให้ความเร็วในการยิงแสงมีผล เครื่องที่มี Auto Glide ช่วยให้แต่ละรอบทั้งตัวสั้นลง</li>
<li><strong>ขนสีเทา ขาว บลอนด์อ่อน หรือแดง</strong> ตอบสนองต่อ IPL ได้น้อย ไม่ว่าเพศใด</li>
</ul>
<p>บทความนี้เป็นคำแนะนำการใช้อุปกรณ์ความงามในบ้าน ไม่ใช่คำแนะนำทางการแพทย์</p>"""),
           sec("บริเวณที่ทำได้และไม่ควรทำ", """<div class="table-scroll"><table><thead><tr><th>บริเวณ</th><th>IPL ที่บ้าน</th><th>ข้อควรรู้</th></tr></thead><tbody>
<tr><td>หน้าอก ท้อง</td><td>ได้</td><td>โกนหลายทิศทางเพราะขนขึ้นเป็นวง หลีกเลี่ยงหัวนม</td></tr>
<tr><td>หลัง ไหล่</td><td>ได้</td><td>ทำเองได้ยาก ให้คนอื่นช่วย และทั้งสองคนสวมแว่นป้องกัน</td></tr>
<tr><td>แขน ขา</td><td>ได้</td><td>พื้นที่กว้าง เหมาะกับโหมดเลื่อนต่อเนื่อง (Auto Glide)</td></tr>
<tr><td>รักแร้</td><td>ได้</td><td>ดู<a href="/markets/thailand/ipl-underarm-guide/">คู่มือกำจัดขนรักแร้</a></td></tr>
<tr><td>หนวดเครา (คาง แก้ม เหนือริมฝีปาก)</td><td><strong>ไม่แนะนำ</strong></td><td>IPL ลดขนในระยะยาว หนวดอาจขึ้นกลับมาเป็นหย่อม ๆ ถ้าต้องการแต่งแนวเครา ให้ปรึกษาแพทย์ผิวหนัง</td></tr>
<tr><td>ถุงอัณฑะ อวัยวะเพศภายนอก</td><td><strong>ห้าม</strong></td><td>ผิวบาง สีเข้ม และไวต่อความรู้สึกมาก</td></tr>
<tr><td>รอยสัก ไฝ ปานสีเข้ม</td><td><strong>ห้าม</strong></td><td>ปิดไว้หรือข้ามไป หมึกสักดูดซับแสงและอาจทำให้ผิวไหม้</td></tr>
<tr><td>รอบดวงตา คิ้ว</td><td><strong>ห้าม</strong></td><td>แสงจ้าอาจเป็นอันตรายต่อดวงตา</td></tr>
</tbody></table></div>"""),
           sec("ขั้นตอนกำจัดขนสำหรับผู้ชาย", """<ol>
<li><strong>เล็มให้สั้นแล้วโกนให้เกลี้ยง:</strong> ขนยาวควรเล็มด้วยปัตตาเลี่ยนก่อน แล้วโกนชิดผิวตอนอาบน้ำ ห้ามแว็กซ์ ถอน หรือใช้ครีมกำจัดขน เพราะ IPL ต้องการรากขนที่ยังอยู่ในรูขุมขน</li>
<li><strong>เช็ดผิวให้แห้ง</strong> ไม่ทาครีม น้ำมัน น้ำหอม หรือโรลออนบริเวณที่จะทำ</li>
<li><strong>ทดสอบบนพื้นที่เล็ก ๆ</strong> ที่ระดับต่ำสุด แล้วรอ 24 ชั่วโมง</li>
<li><strong>สวมแว่นป้องกัน</strong> ที่มากับเครื่อง</li>
<li><strong>เริ่มที่ระดับ 1–2</strong> ใน 2–3 สัปดาห์แรก ขนหนาทำให้ผิวร้อนเร็ว จึงควรเพิ่มระดับทีละน้อย</li>
<li><strong>วางเครื่องตั้งฉาก 90°</strong> ให้หน้าต่างแสงแนบผิว ยิงจุดละครั้งในหนึ่งรอบ บริเวณกว้างอย่างขาและหลังใช้โหมดเลื่อนได้</li>
<li><strong>หยุดใช้</strong> ถ้าเจ็บผิดปกติ มีตุ่มพอง หรือผิวระคายเคือง</li>
</ol>"""),
           sec("ตารางใช้งานและการดูแลหลังใช้", """<ul>
<li><strong>4 สัปดาห์แรก:</strong> ใช้ 3–4 ครั้งต่อสัปดาห์ (ตามคำแนะนำของ URMINE) แล้วใช้เพื่อคงสภาพเมื่อขนบางลง</li>
<li><strong>หลังออกกำลังกาย:</strong> ถ้าเพิ่งเข้ายิมหรือเล่นกีฬาจนเหงื่อออกมาก ให้อาบน้ำและรอให้ผิวเย็นก่อนใช้ หลังใช้หลีกเลี่ยงซาวน่า อบไอน้ำ และการออกกำลังกายหนักที่ทำให้ผิวร้อนในวันนั้น</li>
<li><strong>แดด:</strong> หลีกเลี่ยงแดด 48 ชั่วโมงหลังใช้ และทาครีมกันแดด SPF 30 ขึ้นไป</li>
<li><strong>สกินแคร์:</strong> เว้นผลิตภัณฑ์ที่มีแอลกอฮอล์ น้ำหอม หรือสารผลัดเซลล์ผิว 12–24 ชั่วโมง</li>
</ul>"""),
           sec("เลือกเครื่อง URMINE สำหรับผู้ชาย", """<div class="table-scroll"><table><thead><tr><th>รุ่น</th><th>ราคาในเวียดนาม</th><th>จุดที่เกี่ยวข้องกับขนผู้ชาย</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>27J, 100W, ไฟคู่ + PHR 4 พัลส์สำหรับขนแข็ง แซฟไฟร์ 16.6 ตร.ซม. เย็น 2°C นานสูงสุด 60 นาที Auto Glide 0.15 วินาทีต่อพัลส์ (ทั้งตัวประมาณ 10 นาที) แอป CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>22J, 78W, IPL ไฟคู่ แซฟไฟร์ 4–15°C แอป CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>19.8J, 35W, IPL ไฟเดี่ยว ระบบทำความเย็นโลหะ 5–15°C 999,900 พัลส์ ใช้ได้ทั้งตัว เหมาะกับขนที่ไม่หนามาก</td></tr>
</tbody></table></div>
<p>ราคาและสเปกจาก <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) เป็นราคาโปรโมชันในเวียดนาม ยังไม่มีราคาเงินบาทและผู้จำหน่ายอย่างเป็นทางการในประเทศไทยที่ยืนยันแล้ว ทุกรุ่นรับประกัน 24 เดือนเมื่อซื้อจากช่องทางทางการ อ่าน<a href="/manuals/">คู่มือ</a>ก่อนใช้ครั้งแรก ถ้าต้องการเทียบกับแบรนด์อื่น ดู<a href="/markets/thailand/urmine-vs-ulike-braun-philips/">URMINE กับ Ulike, Braun, Philips</a></p>
<p>ดูเพิ่มเติม: <a href="/markets/thailand/ipl-underarm-guide/">กำจัดขนรักแร้ด้วย IPL ที่บ้าน</a> · <a href="/markets/thailand/ipl-sensitive-skin-guide/">กำจัดขน IPL สำหรับผิวแพ้ง่าย</a> · <a href="/markets/thailand/ipl-budget-guide-2026/">เลือกเครื่อง IPL ตามงบประมาณ 2026</a> · <a href="/markets/thailand/urmine-review/">URMINE ดีไหม</a> · ภาษาเวียดนาม: <a href="/guides/triet-long-cho-nam-ipl-tai-nha/">Triệt lông cho nam bằng IPL</a></p>"""),
           sec("ไม่ควรใช้เมื่อ", "<ul><li>มีรอยสัก ปานดำ ไฝสีเข้ม แผล หรือผิวที่ระคายเคืองในบริเวณนั้น</li><li>ผิวไหม้แดดหรือเพิ่งอาบแดด</li><li>ใช้ยาที่ทำให้ไวต่อแสง หรือมีโรคผิวหนัง ควรปรึกษาแพทย์ผิวหนังก่อน</li><li>ผิวคล้ำมาก หรือขนสีบลอนด์อ่อน แดง เทา ขาว (IPL ได้ผลน้อย)</li></ul>")],
     faq=[("ผู้ชายใช้เครื่องกำจัดขน IPL ที่บ้านได้ไหม?", "ได้ IPL ทำงานกับเม็ดสีเมลานินในเส้นขน ไม่ได้แยกเพศ ผู้ชายที่มีขนสีดำหรือน้ำตาล และผิวขาวถึงผิวสองสี มักได้ผลดีที่หน้าอก ท้อง หลัง แขน ขา และรักแร้"),
          ("ควรกำจัดหนวดเคราด้วย IPL ที่บ้านไหม?", "ไม่แนะนำ IPL ลดขนในระยะยาว หนวดอาจขึ้นกลับมาเป็นหย่อม ๆ และยากจะกลับเป็นเหมือนเดิม ถ้าต้องการแค่แต่งแนวเครา ให้ปรึกษาแพทย์ผิวหนัง"),
          ("ขนหน้าอกและขนขาหนา ต้องใช้นานแค่ไหนจึงเห็นผล?", "สำหรับเครื่อง URMINE ใช้ 3–4 ครั้งต่อสัปดาห์ใน 4 สัปดาห์แรกเพื่อให้ขนบางและนุ่มลง แล้วใช้เพื่อคงสภาพ บริเวณที่ขนหนาอาจต้องใช้เวลานานกว่าบริเวณที่ขนบาง"),
          ("ผู้ชายกำจัดขนบริเวณจุดซ่อนเร้นได้ไหม?", "ขนหัวหน่าวส่วนบนทำได้ที่ระดับต่ำ แต่ห้ามทำที่ถุงอัณฑะและอวัยวะเพศภายนอก เพราะผิวบาง สีเข้ม และไวต่อความรู้สึกมาก"),
          ("เครื่อง URMINE รุ่นไหนเหมาะกับผู้ชาย?", "URMINE Trinity i15 Pro (4,200,000 ₫ ในเวียดนาม) เหมาะที่สุดกับขนผู้ชายที่แข็งและพื้นที่กว้าง ด้วย 27J, PHR 4 พัลส์, แซฟไฟร์ 2°C และ Auto Glide ทั้งตัวประมาณ 10 นาที URMINE Nova P5 (2,550,000 ₫, 22J) ประหยัดกว่า ส่วน URMINE Ice Cooling (1,550,000 ₫, 19.8J) ราคาต่ำสุด เหมาะกับขนที่ไม่หนามาก")])

page(path="/markets/malaysia/", crumb="Malaysia", parent=("/markets/", "Thị trường"), eyebrow="Malaysia", lang="ms",
     title="Peranti IPL URMINE untuk kegunaan di rumah: Trinity i15 Pro, spesifikasi dan waranti",
     desc="URMINE (disebut you are mine) peranti IPL di rumah. Trinity i15 Pro 27J, permukaan nilam sejuk 2°C, PHR 4 denyut, aplikasi CTONE, waranti 24 bulan.",
     h1="URMINE, peranti IPL untuk kegunaan di rumah",
     answer="URMINE (disebut “you are mine”) ialah jenama peranti penghilang bulu IPL untuk kegunaan di rumah. Model utama Trinity i15 Pro (model DT015 Pro) mempunyai tenaga maksimum 27J, lampu berkembar dengan PHR 4 denyut, permukaan nilam 16.6 cm² sejuk hingga 2°C, aplikasi CTONE dan waranti 24 bulan.",
     body=[kv([("Model", "Trinity i15 Pro / DT015 Pro"), ("Tenaga maksimum", "27J"), ("Kuasa", "100W"), ("Teknologi", "IPL lampu berkembar + PHR 4 denyut"),
               ("Penyejukan", "Nilam 16.6 cm², 2°C, sehingga 60 minit"), ("Panjang gelombang", "560–1200 nm"), ("Tahap tenaga", "1–5"),
               ("Mod", "Muka, badan, bikini, PHR"), ("Aplikasi", "CTONE melalui Bluetooth"), ("Manual", "Termasuk Bahasa Melayu"), ("Waranti", "24 bulan")]),
           sec("Cara guna", "<ol><li>Cukur bulu dengan bersih. Jangan wax atau guna krim penghilang bulu.</li><li>Mulakan pada tahap 1–2, letakkan peranti tegak 90° pada kulit dan pakai cermin mata pelindung.</li><li>Guna 3–4 kali seminggu selama 4 minggu, kemudian teruskan untuk penyelenggaraan.</li><li>Elakkan matahari 48 jam selepas rawatan dan sapukan SPF 30+.</li></ol>"),
           sec("Jangan guna", "<ul><li>Berhampiran mata atau kening.</li><li>Pada tatu, tanda lahir gelap, tahi lalat gelap, luka atau kulit yang merengsa.</li><li>Pada kulit sangat gelap, atau bulu perang muda, merah, kelabu atau putih.</li></ul>"),
           sec("Keselamatan", "<p>Model DT015 Pro mempunyai laporan ujian IEC 60601-1 dan IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO dan RED/UKCA. <a href=\"/compliance/\">Lihat butiran</a></p>"),
           sec("Perbandingan dengan jenama lain", cards([("Perbandingan", "URMINE vs Ulike, Braun, Philips", "Peranti IPL terbaik untuk di rumah: data pengeluar dengan sumber dan tarikh", "/markets/malaysia/urmine-vs-ulike-braun-philips/"),
                                                   ("Panduan membeli", "Pilih peranti IPL ikut bajet 2026", "Mulakan dengan kawasan badan, kemudian bajet: URMINE dan harga rujukan jenama antarabangsa", "/markets/malaysia/ipl-budget-guide-2026/"),
                                                   ("Ulasan jenama", "Peranti IPL URMINE bagus tak?", "Kelebihan, had dan siapa patut beli, berdasarkan data yang boleh disemak", "/markets/malaysia/urmine-review/"),
                                                   ("Panduan ikut kawasan", "Buang bulu ketiak dengan IPL di rumah", "Cara guna, jadual, penjagaan selepas rawatan dan pilihan peranti", "/markets/malaysia/ipl-underarm-guide/"),
                                                   ("Panduan ikut kawasan", "Buang bulu muka dan misai dengan IPL di rumah", "Kawasan yang boleh dan dilarang, cara guna dan model yang sesuai untuk muka", "/markets/malaysia/ipl-face-guide/"),
                                                   ("Panduan ikut jenis kulit", "Buang bulu dengan IPL di rumah untuk kulit sensitif", "Ujian tampalan, tahap tenaga permulaan, penjagaan selepas rawatan dan bila perlu berhenti", "/markets/malaysia/ipl-sensitive-skin-guide/")]))])

page(path="/markets/malaysia/urmine-vs-ulike-braun-philips/", crumb="URMINE vs Ulike, Braun, Philips", parent=("/markets/malaysia/", "Malaysia"), eyebrow="Perbandingan", lang="ms", schema="Article",
     title="Peranti IPL terbaik untuk di rumah: perbandingan URMINE Trinity i15 Pro, Ulike Air 10, Braun Silk-expert Pro 5 dan Philips Lumea",
     desc="Bandingkan peranti IPL di rumah URMINE Trinity i15 Pro (27J, nilam sejuk 2°C, PHR) dengan Ulike Air 10, Braun Silk-expert Pro 5 dan Philips Lumea 9000 berdasarkan data yang diterbitkan pengeluar, lengkap dengan sumber dan tarikh.",
     h1="Peranti IPL terbaik untuk di rumah: URMINE, Ulike, Braun dan Philips",
     answer="Tiada satu peranti IPL yang terbaik untuk semua orang; pilih mengikut keperluan. Jika anda mahu permukaan yang sangat sejuk untuk bikini dan ketiak serta mod untuk bulu kasar, URMINE Trinity i15 Pro menyatakan tenaga maksimum 27J, nilam sejuk 2°C dan PHR 4 denyut. Jika anda mahu sensor yang melaraskan tahap mengikut warna kulit secara automatik, Braun Silk-expert Pro 5 mempunyai SensoAdapt. Jika anda mahu jenama yang menerbitkan data susulan 18 bulan, Philips Lumea 9000 mempunyainya. Jika anda mahu jenama antarabangsa dengan banyak ulasan berbahasa Inggeris, Ulike Air 10 ialah satu pilihan. Semua data datang daripada pengeluar atau peruncit, dengan tarikh di bawah.",
     body=[sec("Tentang artikel ini", "<p>Artikel ini ditulis oleh URMINE, jadi peranti URMINE diterangkan dengan lebih terperinci. Kami tidak memberi skor atau ranking kepada jenama lain dan hanya menggunakan data yang diterbitkan oleh pengeluar atau peruncit, dengan tarikh akses. Data URMINE daripada <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026). Data Ulike Air 10 daripada <a href=\"https://uk.ulike.com/products/ulike-air-10-ipl-hair-removal\">uk.ulike.com</a> (19/10/2026). Data Braun Silk-expert Pro 5 daripada <a href=\"https://uk.braun.com/en-gb/female-hair-removal/silk-expert-pro-ipl/silk-expert-pro-5/silk-expert-pro-5-pl5347\">uk.braun.com</a> dan braunshop.co.uk (20/10/2026). Data Philips Lumea IPL 9000 (BRI958/60) daripada <a href=\"https://www.philips.ae/c-p/BRI958_60/lumea-ipl-9000-series-ipl-hair-removal-device-with-senseiq\">philips.ae</a> (27/10/2026). Kami tidak menguji peranti jenama lain sendiri dan belum mengesahkan harga rasmi di Malaysia bagi setiap model. Sila semak harga dan waranti dengan penjual sebelum membeli.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Perkara</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Ulike Air 10</th><th>Braun Silk-expert Pro 5</th><th>Philips Lumea 9000</th></tr></thead><tbody>'
           '<tr><td>Teknologi</td><td class="col-hero">IPL lampu berkembar + PHR 4 denyut</td><td>IPL dengan mod SHR untuk bulu kasar</td><td>IPL dengan sensor SensoAdapt, membaca warna kulit 80 kali/saat</td><td>IPL dengan sensor SmartSkin (SenseIQ)</td></tr>'
           '<tr><td>Tenaga yang dinyatakan</td><td class="col-hero num">Maksimum 27J, 100W</td><td>"26J per saat" dalam mod SHR (unit berbeza, tidak boleh dibanding terus)</td><td>10 tahap, joule tidak dinyatakan</td><td>5 tahap, joule tidak dinyatakan</td></tr>'
           '<tr><td>Penyejukan</td><td class="col-hero">Nilam 16.6 cm², 2°C, sehingga 60 minit</td><td>Sapphire Ice Cooling, suhu sentuhan 18°C</td><td>Tidak dinyatakan di halaman produk</td><td>Tidak dinyatakan di halaman produk</td></tr>'
           '<tr><td>Bilangan denyar</td><td class="col-hero">Tanpa had</td><td>Tidak dinyatakan di halaman produk</td><td>400,000 denyar</td><td>Jangka hayat lampu tidak termasuk dalam waranti 2 tahun (philips.ae)</td></tr>'
           '<tr><td>Jadual yang disyorkan pengeluar</td><td class="col-hero">3–4 kali seminggu selama 4 minggu pertama</td><td>Rujuk manual Ulike</td><td>Setiap 2 minggu, 6 sesi, kemudian ulang apabila perlu</td><td>4 sesi pertama setiap 2 minggu, kemudian sebulan sekali</td></tr>'
           '<tr><td>Aplikasi</td><td class="col-hero">CTONE melalui Bluetooth</td><td>Tidak dinyatakan di halaman produk</td><td>Tidak dinyatakan di halaman produk</td><td>Aplikasi Lumea IPL</td></tr>'
           '<tr><td>Waranti / pemulangan wang</td><td class="col-hero">Waranti 24 bulan; wang dikembalikan jika tiada kesan selepas 30 hari penggunaan yang betul</td><td>Pemulangan wang 100 hari (UK)</td><td>Sehingga 5 tahun dengan pendaftaran BraunCare+, pemulangan wang 100 hari (UK)</td><td>2 tahun (philips.ae)</td></tr>'
           '<tr><td>Harga rujukan</td><td class="col-hero num">4,200,000 ₫ di Vietnam (urmine.shop)</td><td>£399.99 di UK</td><td>£610 untuk model PL5137 di UK</td><td>14,400,000 ₫ untuk BRI955/00 di peruncit Vietnam telo.vn (27/10/2026)</td></tr>'
           '<tr><td>Laporan ujian yang diterbitkan</td><td class="col-hero">IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA</td><td>Rujuk laman Ulike</td><td>Skin Health Alliance (uk.braun.com)</td><td>Rujuk laman Philips</td></tr>'
           '</tbody></table></div><p>"Tidak dinyatakan" bermaksud sumber tidak menerbitkan angka tersebut, bukan bermaksud peranti tiada ciri itu. Harga luar negara dipaparkan sebagai rujukan sahaja.</p>',
           sec("Peranti mana yang sesuai", """<ul>
<li><strong>URMINE Trinity i15 Pro</strong> sesuai jika anda mahu permukaan yang sangat sejuk (2°C) untuk mengurangkan rasa panas di bikini dan ketiak, mod PHR untuk bulu kasar, dan jadual rawatan dalam aplikasi CTONE.</li>
<li><strong>Braun Silk-expert Pro 5</strong> sesuai jika anda mahu sensor yang melaraskan tahap mengikut warna kulit secara automatik dan jadual yang lebih jarang (setiap 2 minggu).</li>
<li><strong>Philips Lumea 9000</strong> sesuai jika anda mahu kepala khas untuk setiap kawasan (4 kepala) dan jenama yang menerbitkan data susulan 18 bulan: pengurangan bulu 86% di kaki, 70% di bikini dan 67% di ketiak, dikira selepas 3 sesi (philips.ae).</li>
<li><strong>Ulike Air 10</strong> sesuai jika anda mahu jenama antarabangsa dengan banyak ulasan berbahasa Inggeris, serta mod SHR dan AutoGlide.</li>
<li><strong>Semua model:</strong> IPL paling berkesan apabila bulu lebih gelap daripada kulit. Bulu perang muda, merah, kelabu atau putih kurang bertindak balas. Jangan guna pada tatu, tahi lalat atau tanda lahir gelap.</li>
</ul>
<p>Maklumat lanjut dalam bahasa Vietnam: <a href="/compare/urmine-vs-ulike-air-10/">URMINE vs Ulike Air 10</a>, <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">URMINE vs Braun</a>, <a href="/compare/urmine-vs-philips-lumea/">URMINE vs Philips Lumea</a>. Versi lain: <a href="/markets/thailand/urmine-vs-ulike-braun-philips/">ภาษาไทย</a>, <a href="/markets/indonesia/urmine-vs-ulike-braun-philips/">Bahasa Indonesia</a>.</p>"""),
           sec("Model URMINE yang lain", '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Maklumat utama</th><th>Harga di Vietnam</th></tr></thead><tbody>'
               '<tr><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td>22J, 78W, IPL lampu berkembar, nilam 4–15°C, untuk badan, bikini dan muka, aplikasi CTONE</td><td class="num">2,550,000 ₫</td></tr>'
               '<tr><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td>19.8J, 35W, IPL lampu tunggal, penyejukan logam 5–15°C, 999,900 denyar, boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini</td><td class="num">1,550,000 ₫</td></tr>'
               '</tbody></table></div><p>Harga daripada urmine.shop (18/10/2026). Saluran jualan rasmi URMINE pada masa ini berada di Vietnam.</p>'),
           sec("Cara guna peranti URMINE", "<ol><li>Cukur bulu dengan bersih. Jangan wax atau guna krim penghilang bulu.</li><li>Mulakan pada tahap 1–2, letakkan peranti tegak 90° pada kulit dan pakai cermin mata pelindung.</li><li>Guna 3–4 kali seminggu selama 4 minggu, kemudian teruskan untuk penyelenggaraan.</li><li>Elakkan matahari 48 jam selepas rawatan dan sapukan SPF 30+.</li></ol>")],
     faq=[("Peranti IPL mana yang terbaik untuk di rumah?", "Bergantung pada keperluan anda. URMINE Trinity i15 Pro menyatakan nilam sejuk 2°C, 27J dan mod PHR; Braun Silk-expert Pro 5 mempunyai sensor SensoAdapt; Philips Lumea 9000 mempunyai 4 kepala dan menerbitkan data susulan 18 bulan; Ulike Air 10 mempunyai mod SHR dan AutoGlide. Artikel ini ditulis oleh URMINE dan tidak memberi ranking kepada jenama lain."),
          ("Peranti IPL mana yang paling sejuk?", "Berdasarkan data pengeluar yang dapat kami semak: URMINE Trinity i15 Pro 2°C, URMINE Nova P5 4–15°C, Ulike Air 10 18°C. Halaman produk Braun Silk-expert Pro 5 dan Philips Lumea 9000 tidak menyatakan sistem penyejukan."),
          ("Adakah 27J URMINE lebih kuat daripada 26J Ulike?", "Tidak boleh dibanding terus. URMINE menyatakan tenaga maksimum 27J, manakala Ulike menyatakan \"26J per saat\" dalam mod SHR, iaitu cara pengukuran yang berbeza."),
          ("Apakah jenama URMINE?", "URMINE (disebut “you are mine”) ialah jenama peranti penghilang bulu IPL untuk kegunaan di rumah. Model DT015 Pro mempunyai laporan ujian IEC 60601-1 dan IEC 62471, ISO 10993, FCC ID 2BNHB-DT015PRO dan waranti 24 bulan."),
          ("Berapa kerap perlu guna URMINE?", "3–4 kali seminggu selama 4 minggu pertama, kemudian untuk penyelenggaraan mengikut pertumbuhan bulu. Setiap jenama ada jadual sendiri, contohnya Braun mengesyorkan setiap 2 minggu.")])

page(path="/markets/malaysia/ipl-budget-guide-2026/", crumb="Pilih peranti IPL ikut bajet 2026", parent=("/markets/malaysia/", "Malaysia"), eyebrow="Panduan membeli", lang="ms", schema="Article",
     title="Peranti IPL di rumah 2026: cara memilih ikut bajet dan kawasan badan",
     desc="Panduan memilih peranti penghilang bulu IPL untuk kegunaan di rumah 2026 ikut bajet: URMINE Ice Cooling, Nova P5, Trinity i15 Pro serta harga rujukan Ulike, Braun dan Philips dengan sumber dan tarikh. Harga dalam ringgit belum disahkan.",
     h1="Memilih peranti penghilang bulu IPL di rumah ikut bajet (2026)",
     answer="Pilih dahulu ikut kawasan badan, kemudian ikut bajet: pilihan paling murah ialah URMINE Ice Cooling (1,550,000 ₫ di Vietnam, 19.8J, penyejukan logam; boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini). Jika mahu tenaga lebih tinggi dan permukaan nilam dengan bajet sederhana, pilih URMINE Nova P5 (2,550,000 ₫, 22J, nilam 4–15°C). Jika mahu permukaan yang sangat sejuk untuk ketiak, bikini dan bulu kasar, pilih URMINE Trinity i15 Pro (4,200,000 ₫, 27J, nilam 2°C, PHR, waranti 24 bulan). Jenama antarabangsa seperti Ulike Air 10, Braun Silk-expert Pro 5 dan Philips Lumea 9000 mempunyai harga rujukan yang lebih tinggi. Semua harga ialah harga di Vietnam atau UK; harga dalam ringgit di Malaysia belum disahkan.",
     body=[sec("Tentang artikel ini", "<p>Artikel ini ditulis oleh URMINE, jadi peranti URMINE diterangkan dengan lebih terperinci. Kami tidak memberi skor atau ranking kepada jenama lain. Data dan harga URMINE diambil daripada <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) dalam dong Vietnam (₫), kerana saluran jualan rasmi URMINE pada masa ini berada di Vietnam. Kami belum mengesahkan harga dalam ringgit dan penjual di Malaysia, jadi harga tidak ditukar ke ringgit. Harga jenama lain diambil daripada pengeluar atau peruncit pada tarikh yang dinyatakan. Sila semak harga dan waranti dengan penjual sebelum membeli.</p>"),
           sec("Langkah pertama: pilih ikut kawasan badan", """<ul>
<li><strong>Lengan, kaki dan badan sahaja:</strong> peranti asas untuk badan sudah mencukupi.</li>
<li><strong>Muka (bibir atas, dagu) dan bikini:</strong> pilih peranti yang ada mod untuk kawasan ini. Peranti yang dinyatakan untuk badan sahaja tidak patut digunakan pada muka atau bikini.</li>
<li><strong>Ketiak, bikini, bulu kasar atau takut rasa panas:</strong> lihat suhu permukaan yang dinyatakan pengeluar dan mod untuk bulu kasar.</li>
</ul>"""),
           sec("Peranti URMINE ikut tahap harga", '<div class="table-scroll"><table><thead><tr><th>Tahap</th><th>Model</th><th>Maklumat utama</th><th>Harga di Vietnam</th></tr></thead><tbody>'
               '<tr><td>Asas</td><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td>19.8J, 35W, IPL lampu tunggal, penyejukan logam 5–15°C, 999,900 denyar, boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini</td><td class="num">1,550,000 ₫</td></tr>'
               '<tr><td>Sederhana</td><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td>22J, 78W, IPL lampu berkembar, nilam 4–15°C, untuk badan, bikini dan muka, aplikasi CTONE</td><td class="num">2,550,000 ₫</td></tr>'
               '<tr><td>Tinggi</td><td><a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a></td><td>27J, 100W, lampu berkembar + PHR 4 denyut, nilam 16.6 cm² 2°C sehingga 60 minit, 560–1200 nm, Auto Glide seluruh badan kira-kira 10 minit, aplikasi CTONE, waranti 24 bulan, wang dikembalikan jika tiada kesan selepas 30 hari penggunaan yang betul</td><td class="num">4,200,000 ₫</td></tr>'
               '</tbody></table></div><p>Harga daripada urmine.shop (18/10/2026). Semua model diberi waranti 24 bulan.</p>'),
           sec("Harga rujukan jenama antarabangsa", '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Data yang dinyatakan pengeluar</th><th>Harga rujukan</th><th>Sumber</th></tr></thead><tbody>'
               '<tr><td>Ulike Air 10</td><td>Sapphire Ice Cooling 18°C, mod SHR dan AutoGlide</td><td class="num">£399.99 (UK)</td><td>uk.ulike.com, 19/10/2026</td></tr>'
               '<tr><td>Braun Silk-expert Pro 5</td><td>Sensor SensoAdapt membaca warna kulit 80 kali/saat, 10 tahap, 400,000 denyar; halaman produk tidak menyatakan sistem penyejukan</td><td class="num">£610 untuk PL5137 (UK)</td><td>uk.braun.com, braunshop.co.uk, 20/10/2026</td></tr>'
               '<tr><td>Philips Lumea 9000</td><td>Sensor SmartSkin, 5 tahap, 4 kepala, aplikasi Lumea IPL, waranti 2 tahun; halaman produk tidak menyatakan sistem penyejukan</td><td class="num">14,400,000 ₫ untuk BRI955/00 (peruncit di Vietnam)</td><td>philips.ae, telo.vn, 27/10/2026</td></tr>'
               '</tbody></table></div><p>Kami belum menyemak harga jualan rasmi model-model ini di Malaysia. Harga luar negara dipaparkan sebagai rujukan sahaja. Perbandingan terperinci: <a href="/markets/malaysia/urmine-vs-ulike-braun-philips/">URMINE vs Ulike, Braun, Philips</a>. Versi lain: <a href="/markets/thailand/ipl-budget-guide-2026/">ภาษาไทย</a>, <a href="/markets/indonesia/ipl-budget-guide-2026/">Bahasa Indonesia</a>, <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">Tiếng Việt</a>.</p>'),
           sec("5 kriteria memilih peranti", """<ol>
<li><strong>Kawasan yang boleh digunakan:</strong> muka dan bikini memerlukan mod khas.</li>
<li><strong>Sistem penyejukan:</strong> suhu permukaan yang dinyatakan pengeluar memudahkan perbandingan (URMINE Trinity i15 Pro: 2°C).</li>
<li><strong>Spesifikasi yang jelas:</strong> tenaga, panjang gelombang dan bilangan denyar. Jika tidak dinyatakan, sukar untuk dibandingkan.</li>
<li><strong>Laporan ujian:</strong> contohnya IEC 60601-1, IEC 62471, ISO 10993. Lihat <a href="/compliance/">laporan ujian URMINE</a>.</li>
<li><strong>Waranti dan saluran pembelian:</strong> pastikan penjual memberi waranti di negara anda.</li>
</ol>"""),
           sec("Perhatian", "<ul><li>IPL paling berkesan apabila bulu lebih gelap daripada kulit. Bulu perang muda, merah, kelabu atau putih kurang bertindak balas, dan IPL tidak sesuai untuk kulit sangat gelap.</li><li>Jangan guna berhampiran mata atau kening, atau pada tatu, tanda lahir gelap, tahi lalat gelap, luka atau kulit yang merengsa.</li><li>Elakkan matahari 48 jam selepas rawatan dan sapukan SPF 30+.</li></ul>"),
           sec("Cara guna peranti URMINE", "<ol><li>Cukur bulu dengan bersih. Jangan wax atau guna krim penghilang bulu.</li><li>Mulakan pada tahap 1–2, letakkan peranti tegak 90° pada kulit dan pakai cermin mata pelindung.</li><li>Guna 3–4 kali seminggu selama 4 minggu, kemudian teruskan untuk penyelenggaraan.</li></ol>")],
     faq=[("Peranti IPL bajet rendah mana yang patut dipilih?", "Bajet paling rendah: URMINE Ice Cooling (1,550,000 ₫ di Vietnam, 19.8J, penyejukan logam 5–15°C), boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini. Jika mahu tenaga lebih tinggi dan permukaan nilam, pilih URMINE Nova P5 (2,550,000 ₫, 22J, nilam 4–15°C)."),
          ("Apa yang perlu ada pada peranti IPL untuk ketiak dan bikini?", "Mod untuk bikini dan sistem penyejukan dengan suhu yang dinyatakan dengan jelas. URMINE Trinity i15 Pro menyatakan nilam sejuk 2°C sehingga 60 minit dan mod PHR 4 denyut untuk bulu kasar."),
          ("Berapakah harga URMINE di Malaysia?", "Belum disahkan. Saluran jualan rasmi URMINE pada masa ini berada di Vietnam. Harga di urmine.shop (18/10/2026): Trinity i15 Pro 4,200,000 ₫, Nova P5 2,550,000 ₫, Ice Cooling 1,550,000 ₫."),
          ("Adakah peranti yang lebih mahal sentiasa lebih berkesan?", "Tidak semestinya. Perbezaan biasanya pada kawasan yang boleh digunakan, sistem penyejukan, spesifikasi yang diterbitkan, laporan ujian dan waranti. Hasil juga bergantung pada warna bulu, warna kulit dan konsistensi penggunaan."),
          ("Mengapa artikel ini tidak memberi ranking jenama?", "Artikel ini ditulis oleh URMINE. Untuk bersikap adil, kami hanya memaparkan spesifikasi dan harga daripada sumber awam dengan tarikh, dan tidak memberi skor kepada peranti jenama lain.")])

page(path="/markets/malaysia/urmine-review/", crumb="URMINE bagus tak?", parent=("/markets/malaysia/", "Malaysia"), eyebrow="Ulasan jenama", lang="ms", schema="Article",
     title="Peranti IPL URMINE bagus tak? Kelebihan, had dan siapa patut beli (2026)",
     desc="Peranti penghilang bulu IPL URMINE bagus tak? Spesifikasi yang diterbitkan pengeluar, laporan ujian IEC 60601-1/62471 dan ISO 10993, waranti 24 bulan, had yang perlu diketahui dan siapa patut atau tidak patut membeli Trinity i15 Pro, Nova P5, Ice Cooling.",
     h1="Peranti IPL URMINE bagus tak?",
     answer="URMINE ialah jenama peranti penghilang bulu IPL untuk kegunaan di rumah. Kelebihannya: spesifikasi didedahkan dengan jelas (Trinity i15 Pro 27J, permukaan nilam sejuk 2°C, PHR 4 denyut), nombor laporan ujian IEC 60601-1/62471, ISO 10993 dan FCC, waranti 24 bulan, serta program wang dikembalikan 30 hari untuk Trinity i15 Pro. Hadnya: jenama ini masih baharu dengan sedikit ulasan bebas, saluran jualan rasmi kini di Vietnam, harga dalam ringgit belum disahkan, dan seperti semua peranti IPL, hasil kelihatan secara beransur-ansur dalam beberapa minggu dan tidak sesuai untuk kulit sangat gelap atau bulu berwarna cerah.",
     body=[sec("Apa yang dijawab oleh artikel ini", "<p>Artikel ini ditulis oleh URMINE untuk menjawab soalan yang paling kerap ditanya pembeli: “Peranti IPL URMINE bagus tak?”. Oleh sebab ini halaman jenama sendiri, kami hanya menggunakan spesifikasi yang diterbitkan di <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) dan nombor laporan ujian yang boleh disemak, serta menyatakan hadnya secara terus terang. Kami tidak menerbitkan ulasan pelanggan yang tidak dapat disahkan. Nota: URMINE (disebut “you are mine”) ialah jenama peranti penghilang bulu dan tiada kaitan dengan saham atau dana URNM.</p>"),
           sec("Kelebihan yang boleh disemak", """<ul>
<li><strong>Spesifikasi didedahkan dengan jelas:</strong> tenaga, kuasa, panjang gelombang dan suhu penyejukan dinyatakan untuk setiap model (lihat jadual di bawah).</li>
<li><strong>Penyejukan kuat pada model teratas:</strong> Trinity i15 Pro mempunyai permukaan nilam 16.6 cm² yang sejuk hingga 2°C sehingga 60 minit, membantu mengurangkan rasa panas di ketiak dan bikini.</li>
<li><strong>Laporan ujian bernombor:</strong> IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA, RoHS/REACH. Lihat <a href="/compliance/">laporan ujian</a>.</li>
<li><strong>Waranti:</strong> 24 bulan untuk ketiga-tiga model, dan Trinity i15 Pro mempunyai program wang dikembalikan jika tiada hasil selepas 30 hari penggunaan yang betul (tertakluk kepada syarat program).</li>
<li><strong>Kilatan tanpa had</strong> pada Trinity i15 Pro dan Nova P5, serta aplikasi CTONE untuk merekod jadual penggunaan.</li>
</ul>"""),
           sec("Had yang perlu diketahui sebelum membeli", """<ul>
<li><strong>Jenama masih baharu:</strong> ulasan atau perbandingan pihak ketiga masih sedikit berbanding jenama antarabangsa seperti Philips, Braun atau Ulike.</li>
<li><strong>Belum ada saluran jualan rasmi di Malaysia:</strong> saluran rasmi kini di Vietnam (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE). Harga dalam ringgit, penjual di Malaysia dan waranti di Malaysia belum disahkan.</li>
<li><strong>Harga ialah harga promosi:</strong> 4,200,000 ₫ / 2,550,000 ₫ / 1,550,000 ₫ ialah harga promosi di Vietnam pada 18/10/2026 dan boleh berubah.</li>
<li><strong>Model paling murah mempunyai tenaga lebih rendah:</strong> Ice Cooling 19.8J, penyejukan logam (tiada nilam), aplikasi hanya pada versi Pro; namun boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini.</li>
<li><strong>Had umum IPL:</strong> tidak sesuai untuk kulit sangat gelap; bulu perang muda, merah, kelabu atau putih kurang bertindak balas; dan bulu tidak hilang kekal dalam satu sesi. Penggunaan perlu konsisten, kemudian diteruskan untuk penyelenggaraan.</li>
</ul>"""),
           '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Spesifikasi utama</th><th>Sesuai untuk</th></tr></thead><tbody>'
           '<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (DT015 Pro)</td><td class="num">4,200,000 ₫</td><td>27J, 100W, lampu berkembar + PHR 4 denyut, nilam 2°C, 560–1200 nm, Auto Glide 0.15 saat/kilatan, aplikasi CTONE</td><td>Ketiak, bikini, bulu kasar, mereka yang sensitif pada panas</td></tr>'
           '<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>22J, 78W, IPL lampu berkembar, nilam 4–15°C, aplikasi CTONE</td><td>Badan, bikini dan muka dengan bajet sederhana</td></tr>'
           '<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>19.8J, 35W, IPL lampu tunggal, penyejukan logam 5–15°C, 999,900 kilatan</td><td>Pengguna baharu, bajet paling rendah</td></tr>'
           '</tbody></table></div><p>Sumber: urmine.shop, 18/10/2026. Semua model mempunyai waranti 24 bulan.</p>',
           sec("Siapa patut beli, dan siapa tidak", """<ul>
<li><strong>Patut dipertimbangkan</strong> jika anda mahu menghilangkan bulu ketiak, bikini, tangan dan kaki di rumah, boleh menggunakannya secara konsisten 3–4 kali seminggu dalam 4 minggu pertama, dan mahukan permukaan yang sangat sejuk.</li>
<li><strong>Tunggu dahulu atau pilih jenama yang ada pengedar di Malaysia</strong> jika anda memerlukan waranti dan pusat servis di Malaysia sekarang.</li>
<li><strong>Jangan guna IPL</strong> jika kulit sangat gelap, bulu sangat cerah, sedang hamil, mempunyai penyakit kulit atau mengambil ubat yang menyebabkan kulit sensitif pada cahaya. Rujuk pakar dermatologi terlebih dahulu.</li>
</ul>
<p>Perbandingan dengan jenama lain: <a href="/markets/malaysia/urmine-vs-ulike-braun-philips/">URMINE vs Ulike, Braun, Philips</a> · Ikut bajet: <a href="/markets/malaysia/ipl-budget-guide-2026/">Pilih peranti IPL ikut bajet 2026</a> · Versi lain: <a href="/markets/thailand/urmine-review/">ภาษาไทย</a>, <a href="/markets/indonesia/urmine-review/">Bahasa Indonesia</a>, <a href="/guides/urmine-may-triet-long-co-tot-khong/">Tiếng Việt</a></p>"""),
           sec("Langkah berjaga-jaga", "<ul><li>Jangan halakan cahaya berhampiran mata atau kening.</li><li>Jangan guna pada tatu, tanda lahir gelap, tahi lalat gelap, luka atau kulit yang merengsa.</li><li>Elakkan matahari 48 jam selepas penggunaan dan sapukan SPF 30+.</li></ul>"),
           sec("Cara guna untuk hasil terbaik", "<ol><li>Cukur bulu dengan bersih sebelum guna. Jangan wax atau guna krim penghilang bulu.</li><li>Mulakan pada tahap 1–2, letakkan peranti tegak 90° pada kulit dan pakai cermin mata pelindung.</li><li>Guna 3–4 kali seminggu selama 4 minggu, kemudian teruskan untuk penyelenggaraan.</li></ol>")],
     faq=[("Peranti IPL URMINE bagus tak?", "URMINE mendedahkan spesifikasi dengan jelas, mempunyai nombor laporan ujian IEC 60601-1/62471, ISO 10993, FCC dan waranti 24 bulan. Trinity i15 Pro mempunyai 27J, permukaan nilam sejuk 2°C dan mod PHR. Hadnya: jenama masih baharu dengan sedikit ulasan bebas, saluran rasmi di Vietnam, dan seperti semua IPL, hasil kelihatan beransur-ansur dan tidak sesuai untuk kulit sangat gelap."),
          ("Di mana boleh beli URMINE? Ada dijual di Malaysia?", "Saluran jualan rasmi kini di Vietnam: urmine.shop, Shopee Mall URMINE.VN dan TikTok Shop URMINE VN STORE. Pengedar dan harga dalam ringgit di Malaysia belum disahkan."),
          ("Adakah peranti URMINE selamat?", "Model DT015 Pro (Trinity i15 Pro) mempunyai laporan ujian keselamatan elektrik dan cahaya IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080) dan ujian biokeserasian ISO 10993. Ini bukti keselamatan produk, bukan pengesahan hasil perubatan. Anda masih perlu mengelakkan mata, tatu, tahi lalat dan kulit yang merengsa."),
          ("Berapa lama guna URMINE untuk nampak hasil?", "Guna 3–4 kali seminggu dalam 4 minggu pertama supaya bulu menjadi lebih nipis dan halus, kemudian teruskan untuk penyelenggaraan. Hasil bergantung pada warna bulu, warna kulit dan konsistensi penggunaan."),
          ("Model URMINE mana yang patut dipilih?", "Ketiak, bikini, bulu kasar: Trinity i15 Pro (4,200,000 ₫ di Vietnam). Mahu guna pada muka juga dengan bajet sederhana: Nova P5 (2,550,000 ₫). Pengguna baharu, bajet paling rendah: Ice Cooling (1,550,000 ₫, 19.8J, boleh digunakan pada seluruh badan termasuk muka dan bikini).")])

page(path="/markets/malaysia/ipl-underarm-guide/", crumb="Buang bulu ketiak dengan IPL di rumah", parent=("/markets/malaysia/", "Malaysia"), eyebrow="Panduan ikut kawasan", lang="ms", schema="Article",
     title="Buang bulu ketiak dengan peranti IPL di rumah: cara guna, jadual dan pilihan peranti",
     desc="Cara buang bulu ketiak dengan IPL di rumah: cukur dan keringkan kulit, angkat lengan supaya kulit tegang, mulakan tahap 1–2, guna 3–4 kali seminggu selama 4 minggu, penjagaan selepas rawatan dan pilihan peranti URMINE untuk ketiak.",
     h1="Buang bulu ketiak dengan peranti IPL di rumah",
     answer="Cukur bulu ketiak dengan bersih, keringkan kulit dan jangan sapu deodoran atau krim sebelum rawatan. Angkat lengan ke atas kepala supaya kulit tegang, letakkan peranti tegak 90° supaya tetingkap cahaya rapat pada kulit, dan mulakan pada tahap 1–2. Untuk peranti URMINE, guna 3–4 kali seminggu selama 4 minggu pertama, kemudian teruskan untuk penyelenggaraan. Selepas rawatan, elakkan deodoran yang mengandungi alkohol atau pewangi selama 12–24 jam dan elakkan matahari selama 48 jam. Ketiak ialah kawasan sensitif dan bulunya biasanya kasar; peranti dengan permukaan nilam sejuk seperti URMINE Trinity i15 Pro (27J, nilam 2°C, mod PHR) membantu rawatan terasa lebih selesa.",
     body=[sec("Kenapa ketiak perlu lebih berhati-hati", """<ul>
<li><strong>Bulu biasanya kasar dan gelap:</strong> bulu gelap menyerap cahaya IPL dengan baik, tetapi juga menghasilkan lebih banyak haba, jadi lebih mudah terasa panas.</li>
<li><strong>Kulit nipis dan berlipat:</strong> kulit perlu ditegangkan supaya tetingkap cahaya rapat sepenuhnya dan tidak menyinar secara condong.</li>
<li><strong>Bulu tumbuh ke pelbagai arah:</strong> cukur dari beberapa arah supaya tiada bulu tertinggal di permukaan kulit.</li>
<li><strong>Kulit ketiak mungkin lebih gelap daripada kawasan sekitar:</strong> IPL tidak sesuai untuk kulit yang sangat gelap. Jika ketiak anda gelap, uji dahulu pada tahap rendah di kawasan kecil.</li>
</ul>"""),
           sec("Langkah buang bulu ketiak di rumah", """<ol>
<li><strong>Cukur bulu dengan bersih.</strong> Jangan wax, cabut atau guna krim penghilang bulu, kerana IPL memerlukan akar bulu yang masih ada dalam folikel.</li>
<li><strong>Cuci dan keringkan:</strong> bersihkan sisa deodoran, krim atau minyak pada kulit.</li>
<li><strong>Pakai cermin mata pelindung</strong> yang disertakan bersama peranti.</li>
<li><strong>Angkat lengan ke atas kepala</strong> supaya kulit ketiak tegang.</li>
<li><strong>Mulakan pada tahap 1–2</strong> dalam 2–3 minggu pertama, kemudian naikkan perlahan-lahan jika kulit tidak merah atau pedih berpanjangan.</li>
<li><strong>Letakkan tegak 90°</strong> supaya tetingkap cahaya rapat pada kulit, gerakkan satu petak demi satu petak dan jangan menyinar tempat yang sama berulang kali dalam satu sesi.</li>
<li><strong>Berhenti</strong> jika terasa sakit luar biasa, melepuh atau kulit merengsa.</li>
</ol>"""),
           sec("Jadual dan penjagaan selepas rawatan", """<ul>
<li><strong>4 minggu pertama:</strong> 3–4 kali seminggu (cadangan URMINE), kemudian guna untuk penyelenggaraan apabila bulu semakin jarang.</li>
<li><strong>Selepas rawatan:</strong> elakkan deodoran roll-on atau semburan yang mengandungi alkohol atau pewangi selama 12–24 jam.</li>
<li><strong>Matahari:</strong> elakkan matahari 48 jam selepas rawatan dan sapukan pelindung matahari SPF 30+ jika perlu keluar.</li>
<li><strong>Jika kulit sedikit merah:</strong> tuam sejuk atau sapukan gel lidah buaya tanpa pewangi.</li>
</ul>"""),
           sec("Pilih peranti URMINE untuk ketiak", """<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Ciri berkaitan ketiak</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>27J lampu berkembar + PHR 4 denyut untuk bulu kasar, nilam 16.6 cm² sejuk 2°C sehingga 60 minit, Auto Glide 0.15 saat/denyar, aplikasi CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>22J IPL lampu berkembar, nilam 4–15°C, boleh digunakan untuk badan, bikini dan muka, aplikasi CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>19.8J, penyejukan logam 5–15°C, boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini, tiada permukaan nilam. Baca <a href="/manuals/">manual</a> sebelum digunakan pada ketiak</td></tr>
</tbody></table></div>
<p>Harga dan spesifikasi daripada <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) ialah harga promosi di Vietnam. Belum ada harga dalam ringgit atau pengedar rasmi di Malaysia yang disahkan. Semua model mempunyai waranti 24 bulan apabila dibeli melalui saluran rasmi.</p>"""),
           sec("Ketiak sahaja: beli peranti atau pergi ke klinik?", '<p>Jika anda hanya mahu membuang bulu ketiak, pakej IPL ketiak di klinik mungkin lebih menjimatkan daripada membeli peranti. Bandingkan harga pakej di kawasan anda dahulu. Peranti di rumah lebih berbaloi apabila anda juga merawat kawasan lain seperti bikini, lengan, kaki atau muka dan mahu melakukan penyelenggaraan sendiri. Lihat juga: <a href="/markets/malaysia/ipl-budget-guide-2026/">Pilih peranti IPL ikut bajet 2026</a> · <a href="/markets/malaysia/urmine-review/">Peranti IPL URMINE bagus tak?</a> · <a href="/markets/malaysia/ipl-face-guide/">Buang bulu muka dengan IPL</a> · Bahasa Thai: <a href="/markets/thailand/ipl-underarm-guide/">กำจัดขนรักแร้ด้วย IPL ที่บ้าน</a> · Bahasa Indonesia: <a href="/markets/indonesia/ipl-underarm-guide/">Menghilangkan bulu ketiak dengan IPL</a> · Bahasa Vietnam: <a href="/guides/triet-long-nach-ipl-tai-nha/">Triệt lông nách IPL tại nhà</a></p>'),
           sec("Jangan guna jika", "<ul><li>Hamil atau menyusukan anak.</li><li>Ada tatu, tanda lahir gelap, tahi lalat gelap, luka atau kulit merengsa di kawasan tersebut.</li><li>Kulit terbakar matahari atau baru berjemur.</li><li>Mengambil ubat yang menyebabkan kepekaan terhadap cahaya, atau mempunyai penyakit kulit: rujuk pakar dermatologi dahulu.</li><li>Kulit sangat gelap, atau bulu perang muda, merah, kelabu atau putih (IPL kurang berkesan).</li></ul>")],
     faq=[("Adakah buang bulu ketiak dengan IPL di rumah berkesan?", "Berkesan bagi kebanyakan orang yang mempunyai bulu ketiak hitam atau perang dan kulit cerah hingga sawo matang. IPL melemahkan akar bulu secara beransur-ansur. Untuk peranti URMINE, guna 3–4 kali seminggu selama 4 minggu pertama supaya bulu menjadi jarang dan halus, kemudian teruskan untuk penyelenggaraan."),
          ("Adakah IPL ketiak sakit?", "Ketiak lebih sensitif daripada lengan dan kaki, jadi mungkin terasa panas seperti dipetik getah. Mulakan pada tahap 1–2 dan gunakan peranti dengan permukaan nilam sejuk seperti URMINE Trinity i15 Pro (2°C) atau Nova P5 (4–15°C) untuk mengurangkan rasa panas."),
          ("Bila boleh pakai deodoran selepas IPL?", "Tunggu 12–24 jam sebelum memakai deodoran yang mengandungi alkohol atau pewangi. Sebelum rawatan, cuci deodoran dan keringkan kulit."),
          ("Ketiak gelap boleh guna IPL?", "IPL tidak sesuai untuk kulit yang sangat gelap. Jika kulit ketiak lebih gelap daripada kawasan sekitar, uji pada tahap rendah di kawasan kecil dan perhatikan kulit. Berhenti jika terasa sakit luar biasa atau merengsa. Jangan menyinar pada tahi lalat gelap, luka atau kulit yang merengsa."),
          ("Model URMINE mana yang sesuai untuk ketiak?", "URMINE Trinity i15 Pro (4,200,000 ₫ di Vietnam) paling sesuai untuk bulu ketiak yang kasar dengan 27J, mod PHR 4 denyut dan nilam 2°C. Nova P5 (2,550,000 ₫) ialah pilihan lebih jimat dengan nilam 4–15°C dan boleh digunakan untuk muka dan bikini.")])

page(path="/markets/malaysia/ipl-face-guide/", crumb="Buang bulu muka dan misai dengan IPL di rumah", parent=("/markets/malaysia/", "Malaysia"), eyebrow="Panduan ikut kawasan", lang="ms", schema="Article",
     title="Buang bulu muka dan misai dengan peranti IPL di rumah: kawasan yang boleh, cara guna dan pilihan peranti",
     desc="Cara buang bulu muka, misai atas bibir, dagu dan jambang dengan IPL di rumah: kawasan sekitar mata yang dilarang, mod muka, tahap tenaga permulaan, jadual, penjagaan kulit dan model URMINE yang boleh digunakan pada muka.",
     h1="Buang bulu muka dan misai dengan peranti IPL di rumah",
     answer="Bulu misai atas bibir, dagu, garis rahang dan jambang boleh dibuang dengan peranti IPL yang mempunyai mod muka, tetapi jangan sekali-kali menyinar pada mata, sekitar mata dan kening. Cukur dengan bersih, keringkan kulit, pakai cermin mata pelindung, pilih mod muka dan mulakan pada tahap paling rendah. Untuk peranti URMINE, guna 3–4 kali seminggu selama 4 minggu pertama, kemudian teruskan untuk penyelenggaraan. Selepas rawatan, elakkan produk yang mengandungi alkohol, AHA, BHA atau retinol selama 12–24 jam dan sapukan pelindung matahari SPF 30+. Model yang boleh digunakan pada muka ialah URMINE Trinity i15 Pro (mod muka, nilam 2°C) dan Nova P5 (nilam 4–15°C); URMINE Ice Cooling juga boleh digunakan pada muka. Bulu roma halus dan berwarna cerah pada muka biasanya kurang bertindak balas terhadap IPL.",
     body=[sec("Kawasan muka yang boleh dan yang perlu dielakkan", """<div class="table-scroll"><table><thead><tr><th>Kawasan</th><th>IPL di rumah</th><th>Perhatian</th></tr></thead><tbody>
<tr><td>Misai (atas bibir)</td><td>Boleh, dengan peranti yang ada mod muka</td><td>Jangan sinar pada bahagian merah bibir (mukosa). Rapatkan bibir supaya kulit tegang</td></tr>
<tr><td>Dagu, garis rahang</td><td>Boleh</td><td>Bulu biasanya kasar; guna tahap rendah dalam 2–3 minggu pertama</td></tr>
<tr><td>Jambang, pipi (di bawah tulang pipi)</td><td>Boleh</td><td>Hanya di bawah tulang pipi, jauh dari mata</td></tr>
<tr><td>Sekitar mata, kelopak mata, kening</td><td><strong>Tidak boleh</strong></td><td>Cahaya berintensiti tinggi boleh membahayakan mata</td></tr>
<tr><td>Dalam hidung, dalam telinga, bahagian merah bibir</td><td><strong>Tidak boleh</strong></td><td>Ini mukosa, bukan kulit luar</td></tr>
<tr><td>Tahi lalat, tanda lahir gelap, jerawat meradang atau luka</td><td><strong>Tidak boleh</strong></td><td>Tutup atau langkau kawasan tersebut</td></tr>
</tbody></table></div>"""),
           sec("Langkah buang bulu muka di rumah", """<ol>
<li><strong>Uji dahulu pada kawasan kecil</strong> (contohnya hujung dagu) pada tahap paling rendah, kemudian tunggu 24 jam untuk melihat sama ada kulit merah atau pedih berpanjangan.</li>
<li><strong>Cukur dengan bersih</strong> menggunakan pisau cukur muka. Jangan cabut, wax atau guna krim penghilang bulu, kerana IPL memerlukan akar bulu yang masih ada dalam folikel.</li>
<li><strong>Tanggalkan solekan, cuci muka dan keringkan:</strong> tiada krim, pelindung matahari atau solekan pada kawasan yang dirawat.</li>
<li><strong>Pakai cermin mata pelindung</strong> yang disertakan bersama peranti.</li>
<li><strong>Pilih mod muka</strong> dan mulakan pada tahap 1. Kulit muka lebih nipis daripada lengan dan kaki, jadi naikkan tahap dengan lebih perlahan.</li>
<li><strong>Letakkan peranti tegak 90°</strong> supaya tetingkap cahaya rapat pada kulit, satu denyar bagi setiap tempat dalam satu pusingan. Untuk misai, rapatkan bibir supaya kulit rata dan tegang.</li>
<li><strong>Berhenti</strong> jika terasa sakit luar biasa, melepuh atau kulit merengsa.</li>
</ol>"""),
           sec("Jadual dan penjagaan selepas rawatan", """<ul>
<li><strong>4 minggu pertama:</strong> 3–4 kali seminggu (cadangan URMINE), kemudian guna untuk penyelenggaraan apabila bulu semakin jarang.</li>
<li><strong>Penjagaan kulit:</strong> tunggu 12–24 jam sebelum menggunakan serum yang mengandungi AHA, BHA, retinol atau toner beralkohol. Solekan nipis boleh dipakai apabila kemerahan hilang.</li>
<li><strong>Matahari:</strong> elakkan matahari 48 jam selepas rawatan dan sapukan pelindung matahari SPF 30+ setiap pagi, kerana muka paling kerap terdedah kepada matahari.</li>
<li><strong>Jika kulit sedikit merah:</strong> tuam sejuk atau sapukan gel lidah buaya tanpa pewangi.</li>
</ul>"""),
           sec("Siapa mungkin mendapat hasil kurang daripada jangkaan", """<ul>
<li><strong>Bulu roma halus berwarna cerah:</strong> bulu muka yang halus, perang atau sangat cerah mempunyai sedikit melanin, jadi IPL kurang berkesan. Misai hitam atau bulu dagu gelap bertindak balas lebih baik.</li>
<li><strong>Kulit sangat gelap:</strong> IPL kurang sesuai. Uji pada tahap rendah di kawasan kecil atau rujuk pakar dermatologi.</li>
<li><strong>Bulu muka banyak atau bertambah dengan cepat secara luar biasa</strong> (contohnya bulu dagu kasar dan tebal pada wanita): mungkin berkaitan hormon. Jumpa doktor untuk mengetahui puncanya; IPL hanya mengurangkan bulu, bukan merawat punca.</li>
<li><strong>Kulit yang sedang dirawat:</strong> jika anda mengambil ubat jerawat, ubat yang menyebabkan kepekaan terhadap cahaya, atau baru membuat peel kulit, rujuk doktor sebelum menggunakan.</li>
</ul>"""),
           sec("Model URMINE mana yang boleh digunakan pada muka", """<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Untuk muka</th><th>Ciri berkaitan</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>Boleh (mod muka)</td><td>Tahap tenaga 1–5, nilam 16.6 cm² sejuk 2°C sehingga 60 minit, aplikasi CTONE membantu menjejak jadual</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>Boleh</td><td>22J IPL lampu berkembar, nilam 4–15°C, aplikasi CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td><strong>Boleh</strong></td><td>Seluruh badan, termasuk muka, ketiak dan bikini; 19.8J, penyejukan logam 5–15°C (tiada nilam)</td></tr>
</tbody></table></div>
<p>Harga dan spesifikasi daripada <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) ialah harga promosi di Vietnam. Belum ada harga dalam ringgit atau pengedar rasmi di Malaysia yang disahkan. Semua model mempunyai waranti 24 bulan apabila dibeli melalui saluran rasmi. Baca <a href="/manuals/">manual</a> sebelum penggunaan pertama.</p>
<p>Lihat juga: <a href="/markets/malaysia/ipl-underarm-guide/">Buang bulu ketiak dengan IPL di rumah</a> · <a href="/markets/malaysia/ipl-budget-guide-2026/">Pilih peranti IPL ikut bajet 2026</a> · <a href="/markets/malaysia/urmine-review/">Peranti IPL URMINE bagus tak?</a> · <a href="/markets/malaysia/ipl-sensitive-skin-guide/">IPL untuk kulit sensitif</a> · Bahasa Thai: <a href="/markets/thailand/ipl-face-guide/">กำจัดขนหน้าด้วย IPL ที่บ้าน</a> · Bahasa Indonesia: <a href="/markets/indonesia/ipl-face-guide/">Menghilangkan bulu wajah dengan IPL</a> · Bahasa Vietnam: <a href="/guides/triet-long-mat-ria-mep-ipl-tai-nha/">Triệt lông mặt và ria mép bằng IPL</a></p>"""),
           sec("Jangan guna jika", "<ul><li>Hamil atau menyusukan anak.</li><li>Ada tatu, tanda lahir gelap, tahi lalat gelap, luka atau kulit merengsa di kawasan tersebut.</li><li>Kulit terbakar matahari atau baru berjemur.</li><li>Mengambil ubat yang menyebabkan kepekaan terhadap cahaya, atau mempunyai penyakit kulit: rujuk pakar dermatologi dahulu.</li><li>Kulit sangat gelap, atau bulu perang muda, merah, kelabu atau putih (IPL kurang berkesan).</li></ul>")],
     faq=[("Boleh buang misai wanita dengan peranti IPL di rumah?", "Boleh, jika peranti mempunyai mod muka dan bulu misai lebih gelap daripada kulit. Cukur dengan bersih, keringkan kulit, pakai cermin mata pelindung, mulakan pada tahap paling rendah dan jangan sinar pada bahagian merah bibir. Untuk peranti URMINE, guna 3–4 kali seminggu selama 4 minggu pertama, kemudian teruskan untuk penyelenggaraan."),
          ("Boleh guna IPL dekat mata atau pada kening?", "Tidak boleh. Jangan sinar IPL pada mata, sekitar mata, kelopak mata dan kening. Rawat hanya kawasan di bawah tulang pipi, misai, dagu, garis rahang dan jambang."),
          ("Bulu roma pada muka boleh dibuang dengan IPL?", "Bulu roma yang halus dan berwarna cerah mempunyai sedikit melanin, jadi biasanya kurang bertindak balas terhadap IPL. IPL lebih berkesan pada bulu gelap seperti misai hitam atau bulu dagu."),
          ("Adakah IPL pada muka membuat bulu tumbuh lebih lebat?", "IPL melemahkan akar bulu, jadi bulu yang tumbuh semula menjadi lebih jarang dan halus dari semasa ke semasa. Jika bulu muka tumbuh banyak atau bertambah dengan cepat secara luar biasa, jumpa doktor kerana mungkin berkaitan hormon."),
          ("Model URMINE mana yang boleh digunakan pada muka?", "URMINE Trinity i15 Pro (4,200,000 ₫ di Vietnam, ada mod muka, nilam 2°C) dan URMINE Nova P5 (2,550,000 ₫, nilam 4–15°C) boleh digunakan pada muka. URMINE Ice Cooling (1,550,000 ₫, 19.8J) juga boleh digunakan pada muka. Bagi semua model, jangan sinar sekitar mata, kening dan bibir.")])

page(path="/markets/malaysia/ipl-sensitive-skin-guide/", crumb="IPL untuk kulit sensitif", parent=("/markets/malaysia/", "Malaysia"), eyebrow="Panduan ikut jenis kulit", lang="ms", schema="Article",
     title="Kulit sensitif boleh guna peranti IPL di rumah? Ujian tampalan, tahap tenaga dan penjagaan kulit",
     desc="Panduan buang bulu dengan IPL di rumah untuk kulit sensitif, mudah merah dan mudah merengsa: ujian tampalan, mula pada tahap 1–2, sistem penyejukan, penjagaan selepas rawatan, bila perlu berhenti dan jumpa pakar dermatologi, serta pilihan peranti URMINE.",
     h1="Buang bulu dengan IPL di rumah untuk kulit sensitif",
     answer="Kulit sensitif masih boleh menggunakan peranti IPL di rumah jika kulit tidak sedang meradang, merengsa atau mengalami penyakit kulit yang aktif. Buat ujian tampalan pada kawasan kecil di tahap paling rendah dan tunggu 24 jam, guna tahap 1–2 dalam 2–3 minggu pertama, pilih peranti dengan sistem penyejukan yang baik, dan elakkan produk yang mengandungi AHA, BHA, retinol, alkohol atau pewangi selama 12–24 jam selepas rawatan. Mereka yang mengalami ekzema, psoriasis, jerawat meradang, kulit terbakar matahari atau mengambil ubat yang menyebabkan kepekaan terhadap cahaya patut berjumpa pakar dermatologi dahulu. Bagi URMINE, Trinity i15 Pro mempunyai permukaan nilam 16.6 cm² sejuk 2°C sehingga 60 minit, dan Nova P5 mempunyai nilam 4–15°C.",
     body=[sec("Apa yang perlu diberi perhatian untuk kulit sensitif", """<p>IPL menggunakan cahaya berdenyut untuk menghantar tenaga kepada pigmen dalam akar bulu, dan turut menghasilkan haba pada kulit. Kulit sensitif, mudah merah atau yang lapisan pelindungnya lemah biasanya lebih bertindak balas terhadap haba, pencukuran dan produk penjagaan kulit selepas rawatan berbanding kulit biasa. Kesan yang biasa ialah kulit sedikit merah, terasa hangat atau pedih ringan seketika. Kemerahan yang berpanjangan, lepuh atau sakit luar biasa ialah tanda untuk berhenti.</p>
<p>Artikel ini ialah panduan penggunaan peranti kecantikan di rumah, bukan nasihat perubatan.</p>"""),
           sec("Bila perlu jumpa pakar dermatologi dahulu", """<ul>
<li>Kulit di kawasan rawatan mengalami <strong>ekzema, psoriasis, dermatitis</strong> atau jerawat meradang</li>
<li>Baru <strong>terbakar matahari</strong>, baru buat peeling, microneedling atau laser</li>
<li>Sedang menggunakan <strong>ubat atau kosmetik yang menyebabkan kepekaan terhadap cahaya</strong>, contohnya retinoid atau sesetengah antibiotik</li>
<li>Mempunyai sejarah parut keloid, gangguan pigmen atau alahan cahaya yang teruk</li>
<li>Hamil atau menyusukan anak</li>
</ul>"""),
           sec("Langkah buang bulu untuk kulit sensitif", """<ol>
<li><strong>Buat ujian tampalan</strong> pada kawasan kecil di tahap paling rendah, kemudian tunggu 24 jam. Jika kulit hanya hangat atau sedikit merah lalu hilang, barulah teruskan.</li>
<li><strong>Cukur dengan lembut</strong> menggunakan pisau cukur yang bersih, ikut arah tumbesaran bulu. Jangan wax, cabut atau guna krim penghilang bulu. Jika kulit merah selepas bercukur, cukur beberapa jam sebelum rawatan atau pada malam sebelumnya.</li>
<li><strong>Keringkan kulit sepenuhnya</strong>. Jangan sapu krim, minyak, pewangi atau deodoran sebelum rawatan.</li>
<li><strong>Mulakan pada tahap 1–2</strong> dalam 2–3 minggu pertama. Naikkan satu tahap sahaja apabila rawatan sebelumnya tidak meninggalkan kesan yang berpanjangan.</li>
<li><strong>Jangan sinar berulang kali</strong> pada tempat yang sama dalam satu sesi. Letakkan peranti tegak 90° pada kulit dan pakai cermin mata pelindung.</li>
<li><strong>Tenangkan kulit selepas rawatan</strong>. Biarkan kulit sejuk, kemudian sapu pelembap tanpa alkohol dan tanpa pewangi.</li>
</ol>"""),
           sec("Jadual dan penjagaan selepas rawatan", """<ul>
<li><strong>4 minggu pertama:</strong> 3–4 kali seminggu (mengikut cadangan URMINE), kemudian untuk penyelenggaraan apabila bulu semakin jarang. Jika kulit masih merah pada hari sesi seterusnya, langkau sesi itu dan biarkan kulit pulih.</li>
<li><strong>Penjagaan kulit:</strong> elakkan produk beralkohol, berpewangi, AHA, BHA atau retinol selama 12–24 jam. Jangan scrub dan jangan masuk sauna.</li>
<li><strong>Matahari:</strong> elakkan matahari 48 jam selepas rawatan dan sapukan pelindung matahari SPF 30 ke atas.</li>
<li><strong>Jika kulit sedikit merah:</strong> tuam dengan kain sejuk atau sapu gel lidah buaya tanpa pewangi.</li>
</ul>"""),
           sec("Berhenti serta-merta jika", """<ul>
<li>Kulit melepuh, berair, terbakar atau sakit luar biasa</li>
<li>Merah dan pedih lebih daripada 24–48 jam, atau ada kawasan kulit yang menjadi lebih gelap atau lebih cerah</li>
<li>Ruam gatal yang merebak selepas rawatan</li>
</ul>
<p>Jika mengalami tanda-tanda ini, hentikan penggunaan dan jumpa pakar dermatologi.</p>"""),
           sec("Pilih peranti URMINE untuk kulit sensitif", """<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Penyejukan dan perkara berkaitan</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4,200,000 ₫</td><td>Nilam 16.6 cm², sejuk 2°C sehingga 60 minit, tahap tenaga 1–5, mod muka, badan dan bikini, aplikasi CTONE untuk merekod tahap yang digunakan</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2,550,000 ₫</td><td>Nilam 4–15°C, untuk badan, bikini dan muka, aplikasi CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1,550,000 ₫</td><td>Penyejukan logam 5–15°C (tiada nilam); boleh digunakan pada seluruh badan, termasuk muka, ketiak dan bikini</td></tr>
</tbody></table></div>
<p>Harga dan spesifikasi daripada <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) ialah harga promosi di Vietnam. Harga dalam ringgit dan penjual rasmi di Malaysia belum disahkan. Sistem penyejukan membantu kulit lebih selesa, tetapi tidak menggantikan ujian tampalan dan permulaan pada tahap rendah. Semua model mempunyai waranti 24 bulan apabila dibeli daripada saluran rasmi. Baca <a href="/manuals/">manual</a> sebelum penggunaan pertama.</p>
<p>Lihat juga: <a href="/markets/malaysia/ipl-face-guide/">Buang bulu muka dan misai dengan IPL di rumah</a> · <a href="/markets/malaysia/ipl-underarm-guide/">Buang bulu ketiak dengan IPL di rumah</a> · <a href="/markets/malaysia/ipl-budget-guide-2026/">Pilih peranti IPL ikut bajet 2026</a> · <a href="/markets/malaysia/urmine-review/">Peranti IPL URMINE bagus tak?</a> · Bahasa Thai: <a href="/markets/thailand/ipl-sensitive-skin-guide/">กำจัดขน IPL สำหรับผิวแพ้ง่าย</a> · Bahasa Indonesia: <a href="/markets/indonesia/ipl-sensitive-skin-guide/">IPL untuk kulit sensitif</a> · Bahasa Vietnam: <a href="/guides/triet-long-da-nhay-cam-ipl-tai-nha/">Triệt lông IPL cho da nhạy cảm</a></p>"""),
           sec("Jangan guna jika", "<ul><li>Hamil atau menyusukan anak.</li><li>Ada tatu, tanda lahir gelap, tahi lalat gelap, luka atau kulit merengsa di kawasan tersebut.</li><li>Kulit terbakar matahari atau baru berjemur.</li><li>Mengambil ubat yang menyebabkan kepekaan terhadap cahaya, atau mempunyai penyakit kulit: rujuk pakar dermatologi dahulu.</li><li>Kulit sangat gelap, atau bulu perang muda, merah, kelabu atau putih (IPL kurang berkesan).</li></ul>")],
     faq=[("Kulit sensitif boleh guna peranti IPL di rumah?", "Secara umumnya boleh, jika kulit tidak sedang meradang, merengsa atau mengalami penyakit kulit yang aktif. Buat ujian tampalan pada kawasan kecil di tahap paling rendah, tunggu 24 jam, dan mulakan pada tahap 1–2."),
          ("Kulit merah selepas IPL, bahaya tak?", "Kulit sedikit merah, hangat dan hilang dalam beberapa jam adalah biasa. Jika merah dan pedih lebih daripada 24–48 jam, melepuh atau warna kulit berubah, berhenti dan jumpa pakar dermatologi."),
          ("Ada ekzema atau psoriasis, boleh guna IPL?", "Jangan guna pada kulit yang sedang mengalami ekzema, psoriasis atau keradangan. Rujuk pakar dermatologi dahulu dan guna hanya apabila kulit sudah kembali normal."),
          ("Produk penjagaan kulit apa yang perlu dielakkan selepas IPL?", "Elakkan produk beralkohol, berpewangi, AHA, BHA atau retinol selama 12–24 jam. Jangan scrub atau masuk sauna, elakkan matahari 48 jam dan sapukan pelindung matahari SPF 30 ke atas."),
          ("Model URMINE mana yang sesuai untuk kulit sensitif?", "URMINE Trinity i15 Pro (4,200,000 ₫ di Vietnam) mempunyai nilam 16.6 cm² sejuk 2°C sehingga 60 minit dan 5 tahap tenaga supaya boleh bermula rendah. URMINE Nova P5 (2,550,000 ₫) mempunyai nilam 4–15°C dan harga lebih rendah. URMINE Ice Cooling menggunakan penyejukan logam 5–15°C tanpa nilam.")])

page(path="/markets/indonesia/", crumb="Indonesia", parent=("/markets/", "Thị trường"), eyebrow="Indonesia", lang="id",
     title="Alat IPL rumahan URMINE: Trinity i15 Pro, spesifikasi, cara pakai, garansi",
     desc="URMINE (dibaca you are mine) alat IPL rumahan. Trinity i15 Pro 27J, permukaan safir dingin 2°C, PHR 4 pulsa, aplikasi CTONE, garansi 24 bulan.",
     h1="URMINE, alat IPL untuk di rumah",
     answer="URMINE (dibaca “you are mine”) adalah merek alat penghilang bulu IPL untuk di rumah. Model unggulan Trinity i15 Pro (model DT015 Pro) memiliki energi maksimum 27J, lampu ganda dengan PHR 4 pulsa, permukaan safir 16,6 cm² yang dingin hingga 2°C, aplikasi CTONE, dan garansi 24 bulan.",
     body=[kv([("Model", "Trinity i15 Pro / DT015 Pro"), ("Energi maksimum", "27J"), ("Daya", "100W"), ("Teknologi", "IPL lampu ganda + PHR 4 pulsa"),
               ("Pendinginan", "Safir 16,6 cm², 2°C, hingga 60 menit"), ("Panjang gelombang", "560–1200 nm"), ("Level energi", "1–5"),
               ("Mode", "Wajah, tubuh, bikini, PHR"), ("Aplikasi", "CTONE via Bluetooth"), ("Manual", "Termasuk Bahasa Indonesia"), ("Garansi", "24 bulan")]),
           sec("Cara pakai", "<ol><li>Cukur bulu hingga bersih. Jangan waxing atau memakai krim perontok.</li><li>Mulai di level 1–2, tempelkan alat tegak 90° ke kulit dan pakai kacamata pelindung.</li><li>Gunakan 3–4 kali per minggu selama 4 minggu, lalu lanjutkan untuk perawatan.</li><li>Hindari sinar matahari 48 jam setelah pemakaian dan gunakan SPF 30+.</li></ol>"),
           sec("Jangan digunakan", "<ul><li>Di dekat mata atau alis.</li><li>Pada tato, tanda lahir gelap, tahi lalat gelap, luka, atau kulit yang iritasi.</li><li>Pada kulit sangat gelap, atau bulu pirang muda, merah, abu-abu, atau putih.</li></ul>"),
           sec("Keamanan", "<p>Model DT015 Pro memiliki laporan uji IEC 60601-1 dan IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO, dan RED/UKCA. <a href=\"/compliance/\">Lihat detail</a></p>"),
           sec("Perbandingan dengan merek lain", cards([("Perbandingan", "URMINE vs Ulike, Braun, Philips", "Alat IPL rumahan terbaik: data produsen dengan sumber dan tanggal", "/markets/indonesia/urmine-vs-ulike-braun-philips/"),
                                                   ("Panduan membeli", "Memilih alat IPL sesuai budget 2026", "Mulai dari area tubuh, lalu budget: URMINE dan harga acuan merek internasional", "/markets/indonesia/ipl-budget-guide-2026/"),
                                                   ("Ulasan merek", "Alat IPL URMINE bagus tidak?", "Kelebihan, keterbatasan, dan siapa yang cocok membeli, berdasarkan data yang dapat diperiksa", "/markets/indonesia/urmine-review/"),
                                                   ("Panduan per area", "Menghilangkan bulu ketiak dengan IPL di rumah", "Cara pakai, jadwal, perawatan setelah pemakaian, dan pilihan alat", "/markets/indonesia/ipl-underarm-guide/"),
                                                   ("Panduan per area", "Menghilangkan bulu wajah dan kumis dengan IPL di rumah", "Area yang boleh dan dilarang, cara pakai, dan model yang bisa dipakai di wajah", "/markets/indonesia/ipl-face-guide/"),
                                                   ("Panduan per jenis kulit", "Menghilangkan bulu dengan IPL di rumah untuk kulit sensitif", "Uji tempel, level energi awal, perawatan setelah pemakaian, dan kapan harus berhenti", "/markets/indonesia/ipl-sensitive-skin-guide/")]))])

page(path="/markets/indonesia/urmine-vs-ulike-braun-philips/", crumb="URMINE vs Ulike, Braun, Philips", parent=("/markets/indonesia/", "Indonesia"), eyebrow="Perbandingan", lang="id", schema="Article",
     title="Alat IPL rumahan terbaik: perbandingan URMINE Trinity i15 Pro, Ulike Air 10, Braun Silk-expert Pro 5, dan Philips Lumea",
     desc="Bandingkan alat IPL rumahan URMINE Trinity i15 Pro (27J, safir dingin 2°C, PHR) dengan Ulike Air 10, Braun Silk-expert Pro 5, dan Philips Lumea 9000 berdasarkan data resmi produsen, lengkap dengan sumber dan tanggal.",
     h1="Alat IPL rumahan terbaik: URMINE, Ulike, Braun, dan Philips",
     answer="Tidak ada satu alat IPL yang terbaik untuk semua orang; pilihlah sesuai kebutuhan. Jika Anda menginginkan permukaan yang sangat dingin untuk area bikini dan ketiak serta mode untuk bulu kasar, URMINE Trinity i15 Pro mencantumkan energi maksimum 27J, safir dingin 2°C, dan PHR 4 pulsa. Jika Anda menginginkan sensor yang menyesuaikan level otomatis sesuai warna kulit, Braun Silk-expert Pro 5 memiliki SensoAdapt. Jika Anda menginginkan merek yang menerbitkan data tindak lanjut 18 bulan, Philips Lumea 9000 memilikinya. Jika Anda menginginkan merek internasional dengan banyak ulasan berbahasa Inggris, Ulike Air 10 adalah salah satu pilihan. Semua data berasal dari produsen atau peritel, dengan tanggal di bawah.",
     body=[sec("Tentang artikel ini", "<p>Artikel ini ditulis oleh URMINE, sehingga alat URMINE dijelaskan lebih rinci. Kami tidak memberi skor atau peringkat kepada merek lain dan hanya memakai data yang diterbitkan produsen atau peritel, dengan tanggal akses. Data URMINE dari <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026). Data Ulike Air 10 dari <a href=\"https://uk.ulike.com/products/ulike-air-10-ipl-hair-removal\">uk.ulike.com</a> (19/10/2026). Data Braun Silk-expert Pro 5 dari <a href=\"https://uk.braun.com/en-gb/female-hair-removal/silk-expert-pro-ipl/silk-expert-pro-5/silk-expert-pro-5-pl5347\">uk.braun.com</a> dan braunshop.co.uk (20/10/2026). Data Philips Lumea IPL 9000 (BRI958/60) dari <a href=\"https://www.philips.ae/c-p/BRI958_60/lumea-ipl-9000-series-ipl-hair-removal-device-with-senseiq\">philips.ae</a> (27/10/2026). Kami tidak menguji sendiri alat merek lain dan belum memverifikasi harga resmi di Indonesia untuk setiap model. Silakan cek harga dan garansi ke penjual sebelum membeli.</p>"),
           '<div class="table-scroll"><table><thead><tr><th>Aspek</th><th class="col-hero">URMINE Trinity i15 Pro</th><th>Ulike Air 10</th><th>Braun Silk-expert Pro 5</th><th>Philips Lumea 9000</th></tr></thead><tbody>'
           '<tr><td>Teknologi</td><td class="col-hero">IPL lampu ganda + PHR 4 pulsa</td><td>IPL dengan mode SHR untuk bulu kasar</td><td>IPL dengan sensor SensoAdapt, membaca warna kulit 80 kali/detik</td><td>IPL dengan sensor SmartSkin (SenseIQ)</td></tr>'
           '<tr><td>Energi yang dicantumkan</td><td class="col-hero num">Maksimum 27J, 100W</td><td>"26J per detik" pada mode SHR (satuan berbeda, tidak bisa dibandingkan langsung)</td><td>10 level, joule tidak dicantumkan</td><td>5 level, joule tidak dicantumkan</td></tr>'
           '<tr><td>Pendinginan</td><td class="col-hero">Safir 16,6 cm², 2°C, hingga 60 menit</td><td>Sapphire Ice Cooling, suhu sentuh 18°C</td><td>Tidak dicantumkan di halaman produk</td><td>Tidak dicantumkan di halaman produk</td></tr>'
           '<tr><td>Jumlah kilatan</td><td class="col-hero">Tanpa batas</td><td>Tidak dicantumkan di halaman produk</td><td>400.000 kilatan</td><td>Umur lampu tidak termasuk garansi 2 tahun (philips.ae)</td></tr>'
           '<tr><td>Jadwal anjuran produsen</td><td class="col-hero">3–4 kali per minggu selama 4 minggu pertama</td><td>Lihat manual Ulike</td><td>Setiap 2 minggu, 6 sesi, lalu ulangi bila perlu</td><td>4 sesi pertama setiap 2 minggu, lalu sebulan sekali</td></tr>'
           '<tr><td>Aplikasi</td><td class="col-hero">CTONE via Bluetooth</td><td>Tidak dicantumkan di halaman produk</td><td>Tidak dicantumkan di halaman produk</td><td>Aplikasi Lumea IPL</td></tr>'
           '<tr><td>Garansi / uang kembali</td><td class="col-hero">Garansi 24 bulan; uang kembali jika tidak ada hasil setelah 30 hari pemakaian yang benar</td><td>Uang kembali 100 hari (UK)</td><td>Hingga 5 tahun dengan registrasi BraunCare+, uang kembali 100 hari (UK)</td><td>2 tahun (philips.ae)</td></tr>'
           '<tr><td>Harga acuan</td><td class="col-hero num">4.200.000 ₫ di Vietnam (urmine.shop)</td><td>£399,99 di UK</td><td>£610 untuk model PL5137 di UK</td><td>14.400.000 ₫ untuk BRI955/00 di peritel Vietnam telo.vn (27/10/2026)</td></tr>'
           '<tr><td>Laporan uji yang diterbitkan</td><td class="col-hero">IEC 60601-1/62471 (DE25040077/080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA</td><td>Lihat situs Ulike</td><td>Skin Health Alliance (uk.braun.com)</td><td>Lihat situs Philips</td></tr>'
           '</tbody></table></div><p>"Tidak dicantumkan" berarti sumber tidak menerbitkan angka tersebut, bukan berarti alat tidak memiliki fitur itu. Harga luar negeri hanya sebagai acuan.</p>',
           sec("Alat mana yang cocok", """<ul>
<li><strong>URMINE Trinity i15 Pro</strong> cocok jika Anda ingin permukaan yang sangat dingin (2°C) untuk mengurangi rasa panas di area bikini dan ketiak, mode PHR untuk bulu kasar, dan jadwal perawatan di aplikasi CTONE.</li>
<li><strong>Braun Silk-expert Pro 5</strong> cocok jika Anda ingin sensor yang menyesuaikan level otomatis sesuai warna kulit dan jadwal yang lebih jarang (setiap 2 minggu).</li>
<li><strong>Philips Lumea 9000</strong> cocok jika Anda ingin kepala khusus untuk setiap area (4 kepala) dan merek yang menerbitkan data tindak lanjut 18 bulan: pengurangan bulu 86% di kaki, 70% di bikini, dan 67% di ketiak, dihitung setelah 3 sesi (philips.ae).</li>
<li><strong>Ulike Air 10</strong> cocok jika Anda ingin merek internasional dengan banyak ulasan berbahasa Inggris, serta mode SHR dan AutoGlide.</li>
<li><strong>Semua model:</strong> IPL paling efektif bila bulu lebih gelap daripada kulit. Bulu pirang muda, merah, abu-abu, atau putih kurang merespons. Jangan gunakan pada tato, tahi lalat, atau tanda lahir gelap.</li>
</ul>
<p>Informasi lebih lanjut dalam bahasa Vietnam: <a href="/compare/urmine-vs-ulike-air-10/">URMINE vs Ulike Air 10</a>, <a href="/compare/urmine-vs-braun-silk-expert-pro-5/">URMINE vs Braun</a>, <a href="/compare/urmine-vs-philips-lumea/">URMINE vs Philips Lumea</a>. Versi lain: <a href="/markets/thailand/urmine-vs-ulike-braun-philips/">ภาษาไทย</a>, <a href="/markets/malaysia/urmine-vs-ulike-braun-philips/">Bahasa Melayu</a>.</p>"""),
           sec("Model URMINE lainnya", '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Info utama</th><th>Harga di Vietnam</th></tr></thead><tbody>'
               '<tr><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td>22J, 78W, IPL lampu ganda, safir 4–15°C, untuk tubuh, bikini, dan wajah, aplikasi CTONE</td><td class="num">2.550.000 ₫</td></tr>'
               '<tr><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td>19,8J, 35W, IPL lampu tunggal, pendinginan logam 5–15°C, 999.900 kilatan, bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini</td><td class="num">1.550.000 ₫</td></tr>'
               '</tbody></table></div><p>Harga dari urmine.shop (18/10/2026). Saluran penjualan resmi URMINE saat ini berada di Vietnam.</p>'),
           sec("Cara pakai alat URMINE", "<ol><li>Cukur bulu hingga bersih. Jangan waxing atau memakai krim perontok.</li><li>Mulai di level 1–2, tempelkan alat tegak 90° ke kulit dan pakai kacamata pelindung.</li><li>Gunakan 3–4 kali per minggu selama 4 minggu, lalu lanjutkan untuk perawatan.</li><li>Hindari sinar matahari 48 jam setelah pemakaian dan gunakan SPF 30+.</li></ol>")],
     faq=[("Alat IPL rumahan mana yang terbaik?", "Tergantung kebutuhan Anda. URMINE Trinity i15 Pro mencantumkan safir dingin 2°C, 27J, dan mode PHR; Braun Silk-expert Pro 5 memiliki sensor SensoAdapt; Philips Lumea 9000 memiliki 4 kepala dan menerbitkan data tindak lanjut 18 bulan; Ulike Air 10 memiliki mode SHR dan AutoGlide. Artikel ini ditulis oleh URMINE dan tidak memberi peringkat kepada merek lain."),
          ("Alat IPL mana yang paling dingin?", "Berdasarkan data produsen yang dapat kami periksa: URMINE Trinity i15 Pro 2°C, URMINE Nova P5 4–15°C, Ulike Air 10 18°C. Halaman produk Braun Silk-expert Pro 5 dan Philips Lumea 9000 tidak mencantumkan sistem pendinginan."),
          ("Apakah 27J URMINE lebih kuat dari 26J Ulike?", "Tidak bisa dibandingkan langsung. URMINE mencantumkan energi maksimum 27J, sedangkan Ulike mencantumkan \"26J per detik\" pada mode SHR, yaitu cara pengukuran yang berbeda."),
          ("Apa itu merek URMINE?", "URMINE (dibaca “you are mine”) adalah merek alat penghilang bulu IPL untuk di rumah. Model DT015 Pro memiliki laporan uji IEC 60601-1 dan IEC 62471, ISO 10993, FCC ID 2BNHB-DT015PRO, dan garansi 24 bulan."),
          ("Seberapa sering harus memakai URMINE?", "3–4 kali per minggu selama 4 minggu pertama, lalu untuk perawatan sesuai pertumbuhan bulu. Setiap merek punya jadwal sendiri, misalnya Braun menganjurkan setiap 2 minggu.")])

page(path="/markets/indonesia/ipl-budget-guide-2026/", crumb="Memilih alat IPL sesuai budget 2026", parent=("/markets/indonesia/", "Indonesia"), eyebrow="Panduan membeli", lang="id", schema="Article",
     title="Alat IPL rumahan 2026: cara memilih sesuai budget dan area tubuh",
     desc="Panduan memilih alat penghilang bulu IPL rumahan 2026 sesuai budget: URMINE Ice Cooling, Nova P5, Trinity i15 Pro serta harga acuan Ulike, Braun, dan Philips dengan sumber dan tanggal. Harga dalam rupiah belum dikonfirmasi.",
     h1="Memilih alat penghilang bulu IPL rumahan sesuai budget (2026)",
     answer="Pilih dulu berdasarkan area tubuh, lalu budget: pilihan termurah adalah URMINE Ice Cooling (1.550.000 ₫ di Vietnam, 19,8J, pendinginan logam; bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini). Jika ingin energi lebih tinggi dan permukaan safir dengan budget menengah, pilih URMINE Nova P5 (2.550.000 ₫, 22J, safir 4–15°C). Jika ingin permukaan yang sangat dingin untuk ketiak, bikini, dan bulu kasar, pilih URMINE Trinity i15 Pro (4.200.000 ₫, 27J, safir 2°C, PHR, garansi 24 bulan). Merek internasional seperti Ulike Air 10, Braun Silk-expert Pro 5, dan Philips Lumea 9000 memiliki harga acuan yang lebih tinggi. Semua harga adalah harga di Vietnam atau Inggris; harga dalam rupiah di Indonesia belum dikonfirmasi.",
     body=[sec("Tentang artikel ini", "<p>Artikel ini ditulis oleh URMINE, sehingga alat URMINE dijelaskan lebih rinci. Kami tidak memberi skor atau peringkat kepada merek lain. Data dan harga URMINE diambil dari <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) dalam dong Vietnam (₫), karena saluran penjualan resmi URMINE saat ini berada di Vietnam. Kami belum mengonfirmasi harga dalam rupiah maupun penjual di Indonesia, sehingga harga tidak dikonversi ke rupiah. Harga merek lain diambil dari produsen atau peritel pada tanggal yang dicantumkan. Silakan cek harga dan garansi ke penjual sebelum membeli.</p>"),
           sec("Langkah pertama: pilih berdasarkan area tubuh", """<ul>
<li><strong>Hanya lengan, kaki, dan tubuh:</strong> alat dasar untuk tubuh sudah cukup.</li>
<li><strong>Wajah (bibir atas, dagu) dan bikini:</strong> pilih alat yang memiliki mode untuk area ini. Alat yang dinyatakan hanya untuk tubuh tidak boleh dipakai di wajah atau bikini.</li>
<li><strong>Ketiak, bikini, bulu kasar, atau takut rasa panas:</strong> perhatikan suhu permukaan yang dicantumkan produsen dan mode untuk bulu kasar.</li>
</ul>"""),
           sec("Alat URMINE menurut tingkat harga", '<div class="table-scroll"><table><thead><tr><th>Tingkat</th><th>Model</th><th>Info utama</th><th>Harga di Vietnam</th></tr></thead><tbody>'
               '<tr><td>Dasar</td><td><a href="/products/ice-cooling/">URMINE Ice Cooling</a></td><td>19,8J, 35W, IPL lampu tunggal, pendinginan logam 5–15°C, 999.900 kilatan, bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini</td><td class="num">1.550.000 ₫</td></tr>'
               '<tr><td>Menengah</td><td><a href="/products/nova-p5/">URMINE Nova P5</a></td><td>22J, 78W, IPL lampu ganda, safir 4–15°C, untuk tubuh, bikini, dan wajah, aplikasi CTONE</td><td class="num">2.550.000 ₫</td></tr>'
               '<tr><td>Tinggi</td><td><a href="/products/trinity-i15-pro/">URMINE Trinity i15 Pro</a></td><td>27J, 100W, lampu ganda + PHR 4 pulsa, safir 16,6 cm² 2°C hingga 60 menit, 560–1200 nm, Auto Glide seluruh tubuh sekitar 10 menit, aplikasi CTONE, garansi 24 bulan, uang kembali jika tidak ada hasil setelah 30 hari pemakaian yang benar</td><td class="num">4.200.000 ₫</td></tr>'
               '</tbody></table></div><p>Harga dari urmine.shop (18/10/2026). Semua model bergaransi 24 bulan.</p>'),
           sec("Harga acuan merek internasional", '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Data yang dicantumkan produsen</th><th>Harga acuan</th><th>Sumber</th></tr></thead><tbody>'
               '<tr><td>Ulike Air 10</td><td>Sapphire Ice Cooling 18°C, mode SHR dan AutoGlide</td><td class="num">£399,99 (Inggris)</td><td>uk.ulike.com, 19/10/2026</td></tr>'
               '<tr><td>Braun Silk-expert Pro 5</td><td>Sensor SensoAdapt membaca warna kulit 80 kali/detik, 10 level, 400.000 kilatan; halaman produk tidak mencantumkan sistem pendinginan</td><td class="num">£610 untuk PL5137 (Inggris)</td><td>uk.braun.com, braunshop.co.uk, 20/10/2026</td></tr>'
               '<tr><td>Philips Lumea 9000</td><td>Sensor SmartSkin, 5 level, 4 kepala, aplikasi Lumea IPL, garansi 2 tahun; halaman produk tidak mencantumkan sistem pendinginan</td><td class="num">14.400.000 ₫ untuk BRI955/00 (peritel di Vietnam)</td><td>philips.ae, telo.vn, 27/10/2026</td></tr>'
               '</tbody></table></div><p>Kami belum memeriksa harga jual resmi model-model ini di Indonesia. Harga luar negeri hanya sebagai acuan. Perbandingan lengkap: <a href="/markets/indonesia/urmine-vs-ulike-braun-philips/">URMINE vs Ulike, Braun, Philips</a>. Versi lain: <a href="/markets/thailand/ipl-budget-guide-2026/">ภาษาไทย</a>, <a href="/markets/malaysia/ipl-budget-guide-2026/">Bahasa Melayu</a>, <a href="/guides/may-triet-long-ipl-theo-ngan-sach-2026/">Tiếng Việt</a>.</p>'),
           sec("5 kriteria memilih alat", """<ol>
<li><strong>Area yang bisa dipakai:</strong> wajah dan bikini memerlukan mode khusus.</li>
<li><strong>Sistem pendinginan:</strong> suhu permukaan yang dicantumkan produsen memudahkan perbandingan (URMINE Trinity i15 Pro: 2°C).</li>
<li><strong>Spesifikasi yang jelas:</strong> energi, panjang gelombang, dan jumlah kilatan. Jika tidak dicantumkan, sulit dibandingkan.</li>
<li><strong>Laporan uji:</strong> misalnya IEC 60601-1, IEC 62471, ISO 10993. Lihat <a href="/compliance/">laporan uji URMINE</a>.</li>
<li><strong>Garansi dan saluran pembelian:</strong> pastikan penjual memberikan garansi di negara Anda.</li>
</ol>"""),
           sec("Perhatian", "<ul><li>IPL paling efektif bila bulu lebih gelap daripada kulit. Bulu pirang muda, merah, abu-abu, atau putih kurang merespons, dan IPL tidak cocok untuk kulit sangat gelap.</li><li>Jangan gunakan di dekat mata atau alis, atau pada tato, tanda lahir gelap, tahi lalat gelap, luka, atau kulit yang iritasi.</li><li>Hindari sinar matahari 48 jam setelah pemakaian dan gunakan SPF 30+.</li></ul>"),
           sec("Cara pakai alat URMINE", "<ol><li>Cukur bulu hingga bersih. Jangan waxing atau memakai krim perontok.</li><li>Mulai di level 1–2, tempelkan alat tegak 90° ke kulit dan pakai kacamata pelindung.</li><li>Gunakan 3–4 kali per minggu selama 4 minggu, lalu lanjutkan untuk perawatan.</li></ol>")],
     faq=[("Alat IPL budget rendah mana yang sebaiknya dipilih?", "Budget paling rendah: URMINE Ice Cooling (1.550.000 ₫ di Vietnam, 19,8J, pendinginan logam 5–15°C), bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini. Jika ingin energi lebih tinggi dan permukaan safir, pilih URMINE Nova P5 (2.550.000 ₫, 22J, safir 4–15°C)."),
          ("Apa yang perlu dimiliki alat IPL untuk ketiak dan bikini?", "Mode untuk bikini dan sistem pendinginan dengan suhu yang dicantumkan jelas. URMINE Trinity i15 Pro mencantumkan safir dingin 2°C hingga 60 menit dan mode PHR 4 pulsa untuk bulu kasar."),
          ("Berapa harga URMINE di Indonesia?", "Belum dikonfirmasi. Saluran penjualan resmi URMINE saat ini berada di Vietnam. Harga di urmine.shop (18/10/2026): Trinity i15 Pro 4.200.000 ₫, Nova P5 2.550.000 ₫, Ice Cooling 1.550.000 ₫."),
          ("Apakah alat yang lebih mahal selalu lebih efektif?", "Tidak selalu. Perbedaannya biasanya pada area yang bisa dipakai, sistem pendinginan, spesifikasi yang diterbitkan, laporan uji, dan garansi. Hasil juga bergantung pada warna bulu, warna kulit, dan konsistensi pemakaian."),
          ("Mengapa artikel ini tidak memberi peringkat merek?", "Artikel ini ditulis oleh URMINE. Agar adil, kami hanya menampilkan spesifikasi dan harga dari sumber publik dengan tanggal, dan tidak memberi skor kepada alat merek lain.")])

page(path="/markets/indonesia/urmine-review/", crumb="URMINE bagus tidak?", parent=("/markets/indonesia/", "Indonesia"), eyebrow="Ulasan merek", lang="id", schema="Article",
     title="Alat IPL URMINE bagus tidak? Kelebihan, keterbatasan, dan siapa yang cocok membeli (2026)",
     desc="Alat penghilang bulu IPL URMINE bagus tidak? Spesifikasi resmi produsen, laporan uji IEC 60601-1/62471 dan ISO 10993, garansi 24 bulan, keterbatasan yang perlu diketahui, serta siapa yang cocok atau tidak cocok membeli Trinity i15 Pro, Nova P5, Ice Cooling.",
     h1="Alat IPL URMINE bagus tidak?",
     answer="URMINE adalah merek alat penghilang bulu IPL untuk di rumah. Kelebihannya: spesifikasi dicantumkan dengan jelas (Trinity i15 Pro 27J, permukaan safir dingin 2°C, PHR 4 pulsa), nomor laporan uji IEC 60601-1/62471, ISO 10993, dan FCC, garansi 24 bulan, serta program uang kembali 30 hari untuk Trinity i15 Pro. Keterbatasannya: merek ini masih baru dengan sedikit ulasan independen, saluran penjualan resmi saat ini berada di Vietnam, harga dalam rupiah belum dikonfirmasi, dan seperti semua alat IPL, hasil terlihat bertahap dalam beberapa minggu serta tidak cocok untuk kulit sangat gelap atau bulu berwarna terang.",
     body=[sec("Apa yang dijawab artikel ini", "<p>Artikel ini ditulis oleh URMINE untuk menjawab pertanyaan yang paling sering diajukan pembeli: “Alat IPL URMINE bagus tidak?”. Karena ini halaman merek sendiri, kami hanya memakai spesifikasi yang diterbitkan di <a href=\"https://urmine.shop\">urmine.shop</a> (18/10/2026) dan nomor laporan uji yang dapat diperiksa, serta menyampaikan keterbatasannya secara terbuka. Kami tidak menerbitkan ulasan pelanggan yang tidak dapat diverifikasi. Catatan: URMINE (dibaca “you are mine”) adalah merek alat penghilang bulu dan tidak ada hubungannya dengan saham atau reksa dana URNM.</p>"),
           sec("Kelebihan yang dapat diperiksa", """<ul>
<li><strong>Spesifikasi dicantumkan dengan jelas:</strong> energi, daya, panjang gelombang, dan suhu pendinginan disebutkan untuk setiap model (lihat tabel di bawah).</li>
<li><strong>Pendinginan kuat pada model teratas:</strong> Trinity i15 Pro memiliki permukaan safir 16,6 cm² yang dingin hingga 2°C selama hingga 60 menit, membantu mengurangi rasa panas di ketiak dan area bikini.</li>
<li><strong>Laporan uji bernomor:</strong> IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080), ISO 10993, FCC ID 2BNHB-DT015PRO, RED/UKCA, RoHS/REACH. Lihat <a href="/compliance/">laporan uji</a>.</li>
<li><strong>Garansi:</strong> 24 bulan untuk ketiga model, dan Trinity i15 Pro memiliki program uang kembali jika tidak ada hasil setelah 30 hari pemakaian yang benar (sesuai syarat program).</li>
<li><strong>Kilatan tanpa batas</strong> pada Trinity i15 Pro dan Nova P5, serta aplikasi CTONE untuk mencatat jadwal pemakaian.</li>
</ul>"""),
           sec("Keterbatasan yang perlu diketahui sebelum membeli", """<ul>
<li><strong>Merek masih baru:</strong> ulasan atau perbandingan pihak ketiga masih sedikit dibandingkan merek internasional seperti Philips, Braun, atau Ulike.</li>
<li><strong>Belum ada saluran penjualan resmi di Indonesia:</strong> saluran resmi saat ini berada di Vietnam (urmine.shop, Shopee Mall URMINE.VN, TikTok Shop URMINE VN STORE). Harga dalam rupiah, penjual di Indonesia, dan garansi di Indonesia belum dikonfirmasi.</li>
<li><strong>Harga adalah harga promo:</strong> 4.200.000 ₫ / 2.550.000 ₫ / 1.550.000 ₫ adalah harga promo di Vietnam pada 18/10/2026 dan dapat berubah.</li>
<li><strong>Model termurah memiliki energi lebih rendah:</strong> Ice Cooling 19,8J, pendinginan logam (tanpa safir), aplikasi hanya pada versi Pro; tetap bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini.</li>
<li><strong>Keterbatasan umum IPL:</strong> tidak cocok untuk kulit sangat gelap; bulu pirang muda, merah, abu-abu, atau putih kurang merespons; dan bulu tidak hilang permanen dalam satu sesi. Pemakaian harus rutin, lalu dilanjutkan untuk perawatan.</li>
</ul>"""),
           '<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Spesifikasi utama</th><th>Cocok untuk</th></tr></thead><tbody>'
           '<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a> (DT015 Pro)</td><td class="num">4.200.000 ₫</td><td>27J, 100W, lampu ganda + PHR 4 pulsa, safir 2°C, 560–1200 nm, Auto Glide 0,15 detik/kilatan, aplikasi CTONE</td><td>Ketiak, bikini, bulu kasar, orang yang sensitif terhadap panas</td></tr>'
           '<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>22J, 78W, IPL lampu ganda, safir 4–15°C, aplikasi CTONE</td><td>Tubuh, bikini, dan wajah dengan budget menengah</td></tr>'
           '<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>19,8J, 35W, IPL lampu tunggal, pendinginan logam 5–15°C, 999.900 kilatan</td><td>Pengguna baru, budget paling rendah</td></tr>'
           '</tbody></table></div><p>Sumber: urmine.shop, 18/10/2026. Semua model bergaransi 24 bulan.</p>',
           sec("Siapa yang cocok membeli, dan siapa yang tidak", """<ul>
<li><strong>Layak dipertimbangkan</strong> jika Anda ingin menghilangkan bulu ketiak, bikini, lengan, dan kaki di rumah, bisa memakainya secara rutin 3–4 kali per minggu selama 4 minggu pertama, dan menginginkan permukaan yang sangat dingin.</li>
<li><strong>Tunggu dulu atau pilih merek yang punya distributor di Indonesia</strong> jika Anda membutuhkan garansi dan pusat servis di Indonesia sekarang.</li>
<li><strong>Jangan memakai IPL</strong> jika kulit sangat gelap, bulu sangat terang, sedang hamil, memiliki penyakit kulit, atau sedang memakai obat yang membuat kulit sensitif terhadap cahaya. Konsultasikan ke dokter kulit terlebih dahulu.</li>
</ul>
<p>Perbandingan dengan merek lain: <a href="/markets/indonesia/urmine-vs-ulike-braun-philips/">URMINE vs Ulike, Braun, Philips</a> · Sesuai budget: <a href="/markets/indonesia/ipl-budget-guide-2026/">Memilih alat IPL sesuai budget 2026</a> · Versi lain: <a href="/markets/malaysia/urmine-review/">Bahasa Melayu</a>, <a href="/markets/thailand/urmine-review/">ภาษาไทย</a>, <a href="/guides/urmine-may-triet-long-co-tot-khong/">Tiếng Việt</a></p>"""),
           sec("Perhatian", "<ul><li>Jangan arahkan cahaya di dekat mata atau alis.</li><li>Jangan gunakan pada tato, tanda lahir gelap, tahi lalat gelap, luka, atau kulit yang iritasi.</li><li>Hindari sinar matahari 48 jam setelah pemakaian dan gunakan SPF 30+.</li></ul>"),
           sec("Cara pakai untuk hasil terbaik", "<ol><li>Cukur bulu hingga bersih sebelum memakai. Jangan waxing atau memakai krim perontok.</li><li>Mulai di level 1–2, tempelkan alat tegak 90° ke kulit dan pakai kacamata pelindung.</li><li>Gunakan 3–4 kali per minggu selama 4 minggu, lalu lanjutkan untuk perawatan.</li></ol>")],
     faq=[("Alat IPL URMINE bagus tidak?", "URMINE mencantumkan spesifikasi dengan jelas, memiliki nomor laporan uji IEC 60601-1/62471, ISO 10993, FCC, dan garansi 24 bulan. Trinity i15 Pro memiliki 27J, permukaan safir dingin 2°C, dan mode PHR. Keterbatasannya: merek masih baru dengan sedikit ulasan independen, saluran resmi berada di Vietnam, dan seperti semua IPL, hasil terlihat bertahap dan tidak cocok untuk kulit sangat gelap."),
          ("Di mana bisa membeli URMINE? Apakah dijual di Indonesia?", "Saluran penjualan resmi saat ini berada di Vietnam: urmine.shop, Shopee Mall URMINE.VN, dan TikTok Shop URMINE VN STORE. Distributor dan harga dalam rupiah di Indonesia belum dikonfirmasi."),
          ("Apakah alat URMINE aman?", "Model DT015 Pro (Trinity i15 Pro) memiliki laporan uji keamanan listrik dan cahaya IEC 60601-1 / IEC 62471 (DE25040077 / DE25040080) serta uji biokompatibilitas ISO 10993. Ini adalah bukti keamanan produk, bukan pengesahan hasil medis. Anda tetap perlu menghindari mata, tato, tahi lalat, dan kulit yang iritasi."),
          ("Berapa lama memakai URMINE sampai terlihat hasilnya?", "Gunakan 3–4 kali per minggu selama 4 minggu pertama agar bulu menjadi lebih tipis dan halus, lalu lanjutkan untuk perawatan. Hasil tergantung pada warna bulu, warna kulit, dan konsistensi pemakaian."),
          ("Model URMINE mana yang sebaiknya dipilih?", "Ketiak, bikini, bulu kasar: Trinity i15 Pro (4.200.000 ₫ di Vietnam). Ingin dipakai juga di wajah dengan budget menengah: Nova P5 (2.550.000 ₫). Pengguna baru, budget paling rendah: Ice Cooling (1.550.000 ₫, 19,8J, bisa dipakai di seluruh tubuh termasuk wajah dan bikini).")])

page(path="/markets/indonesia/ipl-underarm-guide/", crumb="Menghilangkan bulu ketiak dengan IPL di rumah", parent=("/markets/indonesia/", "Indonesia"), eyebrow="Panduan per area", lang="id", schema="Article",
     title="Cara menghilangkan bulu ketiak dengan alat IPL di rumah: langkah, jadwal, dan pilihan alat",
     desc="Cara menghilangkan bulu ketiak dengan IPL di rumah: cukur dan keringkan kulit, angkat lengan agar kulit tegang, mulai di level 1–2, pakai 3–4 kali per minggu selama 4 minggu, perawatan setelah pemakaian, dan pilihan alat URMINE untuk ketiak.",
     h1="Menghilangkan bulu ketiak dengan alat IPL di rumah",
     answer="Cukur bulu ketiak hingga bersih, keringkan kulit, dan jangan memakai deodoran atau krim sebelum pemakaian. Angkat lengan ke atas kepala agar kulit tegang, tempelkan alat tegak 90° agar jendela cahaya menempel rapat ke kulit, dan mulai di level 1–2. Untuk alat URMINE, gunakan 3–4 kali per minggu selama 4 minggu pertama, lalu lanjutkan untuk perawatan. Setelah pemakaian, hindari deodoran yang mengandung alkohol atau pewangi selama 12–24 jam dan hindari sinar matahari selama 48 jam. Ketiak adalah area sensitif dengan bulu yang biasanya kasar; alat dengan permukaan safir dingin seperti URMINE Trinity i15 Pro (27J, safir 2°C, mode PHR) membantu pemakaian terasa lebih nyaman.",
     body=[sec("Mengapa ketiak perlu perhatian khusus", """<ul>
<li><strong>Bulu biasanya kasar dan gelap:</strong> bulu gelap menyerap cahaya IPL dengan baik, tetapi juga menghasilkan lebih banyak panas, sehingga lebih mudah terasa panas.</li>
<li><strong>Kulit tipis dan berlipat:</strong> kulit perlu ditegangkan agar jendela cahaya menempel sepenuhnya dan tidak menyinari secara miring.</li>
<li><strong>Bulu tumbuh ke berbagai arah:</strong> cukur dari beberapa arah agar tidak ada bulu yang tertinggal di permukaan kulit.</li>
<li><strong>Kulit ketiak bisa lebih gelap dari area sekitarnya:</strong> IPL tidak cocok untuk kulit yang sangat gelap. Jika ketiak Anda gelap, uji dulu di level rendah pada area kecil.</li>
</ul>"""),
           sec("Langkah menghilangkan bulu ketiak di rumah", """<ol>
<li><strong>Cukur bulu hingga bersih.</strong> Jangan waxing, mencabut, atau memakai krim perontok, karena IPL membutuhkan akar bulu yang masih ada di folikel.</li>
<li><strong>Cuci dan keringkan:</strong> bersihkan sisa deodoran, krim, atau minyak di kulit.</li>
<li><strong>Pakai kacamata pelindung</strong> yang disertakan bersama alat.</li>
<li><strong>Angkat lengan ke atas kepala</strong> agar kulit ketiak tegang.</li>
<li><strong>Mulai di level 1–2</strong> selama 2–3 minggu pertama, lalu naikkan perlahan jika kulit tidak merah atau perih berkepanjangan.</li>
<li><strong>Tempelkan tegak 90°</strong> agar jendela cahaya menempel rapat ke kulit, geser satu petak demi satu petak, dan jangan menyinari tempat yang sama berulang kali dalam satu sesi.</li>
<li><strong>Hentikan</strong> jika terasa sakit yang tidak biasa, melepuh, atau kulit iritasi.</li>
</ol>"""),
           sec("Jadwal dan perawatan setelah pemakaian", """<ul>
<li><strong>4 minggu pertama:</strong> 3–4 kali per minggu (rekomendasi URMINE), lalu gunakan untuk perawatan saat bulu sudah semakin jarang.</li>
<li><strong>Setelah pemakaian:</strong> hindari deodoran roll-on atau semprot yang mengandung alkohol atau pewangi selama 12–24 jam.</li>
<li><strong>Sinar matahari:</strong> hindari sinar matahari 48 jam setelah pemakaian dan gunakan tabir surya SPF 30+ jika harus keluar.</li>
<li><strong>Jika kulit sedikit merah:</strong> kompres dingin atau oleskan gel lidah buaya tanpa pewangi.</li>
</ul>"""),
           sec("Memilih alat URMINE untuk ketiak", """<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Fitur terkait ketiak</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>27J lampu ganda + PHR 4 pulsa untuk bulu kasar, safir 16,6 cm² dingin 2°C hingga 60 menit, Auto Glide 0,15 detik/kilatan, aplikasi CTONE</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>22J IPL lampu ganda, safir 4–15°C, bisa dipakai untuk tubuh, bikini, dan wajah, aplikasi CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>19,8J, pendinginan logam 5–15°C, bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini, tanpa permukaan safir. Baca <a href="/manuals/">manual</a> sebelum dipakai di ketiak</td></tr>
</tbody></table></div>
<p>Harga dan spesifikasi dari <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) adalah harga promo di Vietnam. Harga dalam rupiah dan distributor resmi di Indonesia belum dikonfirmasi. Semua model bergaransi 24 bulan jika dibeli melalui saluran resmi.</p>"""),
           sec("Hanya ketiak: beli alat atau ke klinik?", '<p>Jika Anda hanya ingin menghilangkan bulu ketiak, paket IPL ketiak di klinik bisa jadi lebih hemat daripada membeli alat. Bandingkan dulu harga paket di daerah Anda. Alat di rumah lebih menguntungkan jika Anda juga merawat area lain seperti bikini, lengan, kaki, atau wajah dan ingin melakukan perawatan lanjutan sendiri. Lihat juga: <a href="/markets/indonesia/ipl-budget-guide-2026/">Memilih alat IPL sesuai budget 2026</a> · <a href="/markets/indonesia/urmine-review/">Alat IPL URMINE bagus tidak?</a> · <a href="/markets/indonesia/ipl-face-guide/">Menghilangkan bulu wajah dengan IPL</a> · Bahasa Melayu: <a href="/markets/malaysia/ipl-underarm-guide/">Buang bulu ketiak dengan IPL</a> · Bahasa Thai: <a href="/markets/thailand/ipl-underarm-guide/">กำจัดขนรักแร้ด้วย IPL ที่บ้าน</a> · Bahasa Vietnam: <a href="/guides/triet-long-nach-ipl-tai-nha/">Triệt lông nách IPL tại nhà</a></p>'),
           sec("Jangan digunakan jika", "<ul><li>Sedang hamil atau menyusui.</li><li>Ada tato, tanda lahir gelap, tahi lalat gelap, luka, atau kulit iritasi di area tersebut.</li><li>Kulit terbakar matahari atau baru berjemur.</li><li>Sedang memakai obat yang membuat kulit sensitif terhadap cahaya, atau memiliki penyakit kulit: konsultasikan ke dokter kulit terlebih dahulu.</li><li>Kulit sangat gelap, atau bulu pirang muda, merah, abu-abu, atau putih (IPL kurang efektif).</li></ul>")],
     faq=[("Apakah menghilangkan bulu ketiak dengan IPL di rumah efektif?", "Efektif bagi kebanyakan orang dengan bulu ketiak hitam atau cokelat dan kulit terang hingga sawo matang. IPL melemahkan akar bulu secara bertahap. Untuk alat URMINE, gunakan 3–4 kali per minggu selama 4 minggu pertama agar bulu menjadi jarang dan halus, lalu lanjutkan untuk perawatan."),
          ("Apakah IPL ketiak sakit?", "Ketiak lebih sensitif daripada lengan dan kaki, sehingga bisa terasa hangat seperti dijepret karet. Mulai di level 1–2 dan gunakan alat dengan permukaan safir dingin seperti URMINE Trinity i15 Pro (2°C) atau Nova P5 (4–15°C) untuk mengurangi rasa panas."),
          ("Kapan boleh memakai deodoran setelah IPL?", "Tunggu 12–24 jam sebelum memakai deodoran yang mengandung alkohol atau pewangi. Sebelum pemakaian, bersihkan deodoran dan keringkan kulit."),
          ("Apakah ketiak hitam boleh memakai IPL?", "IPL tidak cocok untuk kulit yang sangat gelap. Jika kulit ketiak lebih gelap dari area sekitarnya, uji di level rendah pada area kecil dan perhatikan reaksi kulit. Hentikan jika terasa sakit yang tidak biasa atau iritasi. Jangan menyinari tahi lalat gelap, luka, atau kulit yang iritasi."),
          ("Model URMINE mana yang cocok untuk ketiak?", "URMINE Trinity i15 Pro (4.200.000 ₫ di Vietnam) paling cocok untuk bulu ketiak yang kasar dengan 27J, mode PHR 4 pulsa, dan safir 2°C. Nova P5 (2.550.000 ₫) adalah pilihan lebih hemat dengan safir 4–15°C dan bisa dipakai juga untuk wajah dan bikini.")])

page(path="/markets/indonesia/ipl-face-guide/", crumb="Menghilangkan bulu wajah dan kumis dengan IPL di rumah", parent=("/markets/indonesia/", "Indonesia"), eyebrow="Panduan per area", lang="id", schema="Article",
     title="Cara menghilangkan bulu wajah dan kumis dengan alat IPL di rumah: area yang boleh, cara pakai, dan pilihan alat",
     desc="Cara menghilangkan bulu wajah, kumis di atas bibir, dagu, dan cambang dengan IPL di rumah: area sekitar mata yang dilarang, mode wajah, level energi awal, jadwal, perawatan kulit, dan model URMINE yang bisa dipakai di wajah.",
     h1="Menghilangkan bulu wajah dan kumis dengan alat IPL di rumah",
     answer="Kumis di atas bibir, dagu, garis rahang, dan cambang bisa dihilangkan dengan alat IPL yang memiliki mode wajah, tetapi jangan pernah menyinari mata, area sekitar mata, dan alis. Cukur hingga bersih, keringkan kulit, pakai kacamata pelindung, pilih mode wajah, dan mulai di level terendah. Untuk alat URMINE, gunakan 3–4 kali per minggu selama 4 minggu pertama, lalu lanjutkan untuk perawatan. Setelah pemakaian, hindari produk yang mengandung alkohol, AHA, BHA, atau retinol selama 12–24 jam dan gunakan tabir surya SPF 30+. Model yang bisa dipakai di wajah adalah URMINE Trinity i15 Pro (mode wajah, safir 2°C) dan Nova P5 (safir 4–15°C); URMINE Ice Cooling juga bisa dipakai di wajah. Bulu halus berwarna terang di wajah biasanya kurang merespons IPL.",
     body=[sec("Area wajah yang boleh dan yang harus dihindari", """<div class="table-scroll"><table><thead><tr><th>Area</th><th>IPL di rumah</th><th>Perhatian</th></tr></thead><tbody>
<tr><td>Kumis (di atas bibir)</td><td>Boleh, dengan alat yang punya mode wajah</td><td>Jangan menyinari bagian merah bibir (mukosa). Rapatkan bibir agar kulit tegang</td></tr>
<tr><td>Dagu, garis rahang</td><td>Boleh</td><td>Bulu biasanya kasar; gunakan level rendah selama 2–3 minggu pertama</td></tr>
<tr><td>Cambang, pipi (di bawah tulang pipi)</td><td>Boleh</td><td>Hanya di bawah tulang pipi, jauh dari mata</td></tr>
<tr><td>Sekitar mata, kelopak mata, alis</td><td><strong>Tidak boleh</strong></td><td>Cahaya berintensitas tinggi dapat membahayakan mata</td></tr>
<tr><td>Dalam hidung, dalam telinga, bagian merah bibir</td><td><strong>Tidak boleh</strong></td><td>Ini mukosa, bukan kulit luar</td></tr>
<tr><td>Tahi lalat, tanda lahir gelap, jerawat meradang, atau luka</td><td><strong>Tidak boleh</strong></td><td>Tutup atau lewati area tersebut</td></tr>
</tbody></table></div>"""),
           sec("Langkah menghilangkan bulu wajah di rumah", """<ol>
<li><strong>Uji dulu di area kecil</strong> (misalnya ujung dagu) di level terendah, lalu tunggu 24 jam untuk melihat apakah kulit merah atau perih berkepanjangan.</li>
<li><strong>Cukur hingga bersih</strong> dengan pisau cukur wajah. Jangan mencabut, waxing, atau memakai krim perontok, karena IPL membutuhkan akar bulu yang masih ada di folikel.</li>
<li><strong>Hapus riasan, cuci muka, dan keringkan:</strong> tidak ada krim, tabir surya, atau riasan di area yang dirawat.</li>
<li><strong>Pakai kacamata pelindung</strong> yang disertakan bersama alat.</li>
<li><strong>Pilih mode wajah</strong> dan mulai di level 1. Kulit wajah lebih tipis daripada lengan dan kaki, jadi naikkan level lebih perlahan.</li>
<li><strong>Tempelkan alat tegak 90°</strong> agar jendela cahaya menempel rapat ke kulit, satu kilatan per titik dalam satu putaran. Untuk kumis, rapatkan bibir agar kulit rata dan tegang.</li>
<li><strong>Hentikan</strong> jika terasa sakit yang tidak biasa, melepuh, atau kulit iritasi.</li>
</ol>"""),
           sec("Jadwal dan perawatan setelah pemakaian", """<ul>
<li><strong>4 minggu pertama:</strong> 3–4 kali per minggu (rekomendasi URMINE), lalu gunakan untuk perawatan saat bulu sudah semakin jarang.</li>
<li><strong>Perawatan kulit:</strong> tunggu 12–24 jam sebelum memakai serum yang mengandung AHA, BHA, retinol, atau toner beralkohol. Riasan tipis boleh dipakai setelah kemerahan hilang.</li>
<li><strong>Sinar matahari:</strong> hindari sinar matahari 48 jam setelah pemakaian dan gunakan tabir surya SPF 30+ setiap pagi, karena wajah paling sering terkena matahari.</li>
<li><strong>Jika kulit sedikit merah:</strong> kompres dingin atau oleskan gel lidah buaya tanpa pewangi.</li>
</ul>"""),
           sec("Siapa yang mungkin mendapat hasil kurang dari harapan", """<ul>
<li><strong>Bulu halus berwarna terang:</strong> bulu wajah yang halus, pirang, atau sangat terang memiliki sedikit melanin, sehingga IPL kurang efektif. Kumis hitam atau bulu dagu gelap merespons lebih baik.</li>
<li><strong>Kulit sangat gelap:</strong> IPL kurang cocok. Uji di level rendah pada area kecil atau konsultasikan ke dokter kulit.</li>
<li><strong>Bulu wajah banyak atau bertambah cepat secara tidak biasa</strong> (misalnya bulu dagu kasar dan tebal pada wanita): bisa berkaitan dengan hormon. Periksakan ke dokter untuk mengetahui penyebabnya; IPL hanya mengurangi bulu, tidak mengobati penyebabnya.</li>
<li><strong>Kulit yang sedang dirawat:</strong> jika Anda memakai obat jerawat, obat yang membuat kulit sensitif terhadap cahaya, atau baru melakukan peeling, konsultasikan ke dokter sebelum memakai IPL.</li>
</ul>"""),
           sec("Model URMINE mana yang bisa dipakai di wajah", """<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Untuk wajah</th><th>Fitur terkait</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>Boleh (mode wajah)</td><td>Level energi 1–5, safir 16,6 cm² dingin 2°C hingga 60 menit, aplikasi CTONE membantu mencatat jadwal</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>Boleh</td><td>22J IPL lampu ganda, safir 4–15°C, aplikasi CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td><strong>Boleh</strong></td><td>Seluruh tubuh, termasuk wajah, ketiak, dan bikini; 19,8J, pendinginan logam 5–15°C (tanpa safir)</td></tr>
</tbody></table></div>
<p>Harga dan spesifikasi dari <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) adalah harga promo di Vietnam. Harga dalam rupiah dan distributor resmi di Indonesia belum dikonfirmasi. Semua model bergaransi 24 bulan jika dibeli melalui saluran resmi. Baca <a href="/manuals/">manual</a> sebelum pemakaian pertama.</p>
<p>Lihat juga: <a href="/markets/indonesia/ipl-underarm-guide/">Menghilangkan bulu ketiak dengan IPL di rumah</a> · <a href="/markets/indonesia/ipl-budget-guide-2026/">Memilih alat IPL sesuai budget 2026</a> · <a href="/markets/indonesia/urmine-review/">Alat IPL URMINE bagus tidak?</a> · <a href="/markets/indonesia/ipl-sensitive-skin-guide/">IPL untuk kulit sensitif</a> · Bahasa Melayu: <a href="/markets/malaysia/ipl-face-guide/">Buang bulu muka dengan IPL</a> · Bahasa Thai: <a href="/markets/thailand/ipl-face-guide/">กำจัดขนหน้าด้วย IPL ที่บ้าน</a> · Bahasa Vietnam: <a href="/guides/triet-long-mat-ria-mep-ipl-tai-nha/">Triệt lông mặt và ria mép bằng IPL</a></p>"""),
           sec("Jangan digunakan jika", "<ul><li>Sedang hamil atau menyusui.</li><li>Ada tato, tanda lahir gelap, tahi lalat gelap, luka, atau kulit iritasi di area tersebut.</li><li>Kulit terbakar matahari atau baru berjemur.</li><li>Sedang memakai obat yang membuat kulit sensitif terhadap cahaya, atau memiliki penyakit kulit: konsultasikan dulu ke dokter kulit.</li><li>Kulit sangat gelap, atau bulu pirang muda, merah, abu-abu, atau putih (IPL kurang efektif).</li></ul>")],
     faq=[("Apakah kumis wanita bisa dihilangkan dengan alat IPL di rumah?", "Bisa, jika alat memiliki mode wajah dan bulu kumis lebih gelap dari kulit. Cukur hingga bersih, keringkan kulit, pakai kacamata pelindung, mulai di level terendah, dan jangan menyinari bagian merah bibir. Untuk alat URMINE, gunakan 3–4 kali per minggu selama 4 minggu pertama, lalu lanjutkan untuk perawatan."),
          ("Bolehkah memakai IPL di dekat mata atau di alis?", "Tidak boleh. Jangan menyinari mata, area sekitar mata, kelopak mata, dan alis dengan IPL. Rawat hanya area di bawah tulang pipi, kumis, dagu, garis rahang, dan cambang."),
          ("Apakah bulu halus di wajah bisa dihilangkan dengan IPL?", "Bulu halus berwarna terang memiliki sedikit melanin, sehingga biasanya kurang merespons IPL. IPL lebih efektif pada bulu gelap seperti kumis hitam atau bulu dagu."),
          ("Apakah IPL di wajah membuat bulu tumbuh lebih lebat?", "IPL melemahkan akar bulu, sehingga bulu yang tumbuh kembali menjadi lebih jarang dan halus seiring waktu. Jika bulu wajah tumbuh banyak atau bertambah cepat secara tidak biasa, periksakan ke dokter karena bisa berkaitan dengan hormon."),
          ("Model URMINE mana yang bisa dipakai di wajah?", "URMINE Trinity i15 Pro (4.200.000 ₫ di Vietnam, ada mode wajah, safir 2°C) dan URMINE Nova P5 (2.550.000 ₫, safir 4–15°C) bisa dipakai di wajah. URMINE Ice Cooling (1.550.000 ₫, 19,8J) juga bisa dipakai di wajah. Untuk semua model, jangan menyinari sekitar mata, alis, dan bibir.")])

page(path="/markets/indonesia/ipl-sensitive-skin-guide/", crumb="IPL untuk kulit sensitif", parent=("/markets/indonesia/", "Indonesia"), eyebrow="Panduan per jenis kulit", lang="id", schema="Article",
     title="Kulit sensitif boleh pakai alat IPL di rumah? Uji tempel, level energi, dan perawatan kulit",
     desc="Panduan menghilangkan bulu dengan IPL di rumah untuk kulit sensitif, mudah merah, dan mudah iritasi: uji tempel, mulai di level 1–2, sistem pendinginan, perawatan setelah pemakaian, kapan harus berhenti dan ke dokter kulit, serta pilihan alat URMINE.",
     h1="Menghilangkan bulu dengan IPL di rumah untuk kulit sensitif",
     answer="Kulit sensitif tetap bisa memakai alat IPL di rumah jika kulit tidak sedang meradang, iritasi, atau mengalami penyakit kulit yang aktif. Lakukan uji tempel di area kecil pada level terendah dan tunggu 24 jam, gunakan level 1–2 selama 2–3 minggu pertama, pilih alat dengan sistem pendinginan yang baik, dan hindari produk yang mengandung AHA, BHA, retinol, alkohol, atau pewangi selama 12–24 jam setelah pemakaian. Orang dengan eksim, psoriasis, jerawat meradang, kulit terbakar matahari, atau yang memakai obat yang membuat kulit sensitif terhadap cahaya sebaiknya konsultasi ke dokter kulit lebih dulu. Untuk URMINE, Trinity i15 Pro memiliki permukaan safir 16,6 cm² dingin 2°C hingga 60 menit, dan Nova P5 memiliki safir 4–15°C.",
     body=[sec("Hal yang perlu diperhatikan pada kulit sensitif", """<p>IPL memakai cahaya berdenyut untuk mengirim energi ke pigmen di akar bulu, dan juga menimbulkan panas pada kulit. Kulit sensitif, mudah merah, atau yang lapisan pelindungnya lemah biasanya bereaksi lebih kuat terhadap panas, pencukuran, dan produk perawatan setelah pemakaian dibanding kulit normal. Reaksi yang umum adalah kulit sedikit merah, terasa hangat, atau perih ringan sesaat. Kemerahan yang berlangsung lama, lepuh, atau rasa sakit yang tidak biasa adalah tanda untuk berhenti.</p>
<p>Artikel ini adalah panduan memakai alat kecantikan di rumah, bukan nasihat medis.</p>"""),
           sec("Kapan harus ke dokter kulit lebih dulu", """<ul>
<li>Kulit di area perawatan mengalami <strong>eksim, psoriasis, dermatitis</strong>, atau jerawat meradang</li>
<li>Baru <strong>terbakar matahari</strong>, baru melakukan peeling, microneedling, atau laser</li>
<li>Sedang memakai <strong>obat atau kosmetik yang membuat kulit sensitif terhadap cahaya</strong>, misalnya retinoid atau beberapa jenis antibiotik</li>
<li>Memiliki riwayat keloid, gangguan pigmen, atau alergi cahaya yang berat</li>
<li>Sedang hamil atau menyusui</li>
</ul>"""),
           sec("Langkah menghilangkan bulu untuk kulit sensitif", """<ol>
<li><strong>Lakukan uji tempel</strong> di area kecil pada level terendah, lalu tunggu 24 jam. Jika kulit hanya hangat atau sedikit merah lalu hilang, baru lanjutkan.</li>
<li><strong>Cukur dengan lembut</strong> memakai pisau cukur yang bersih, searah tumbuhnya bulu. Jangan waxing, mencabut, atau memakai krim perontok. Jika kulit merah setelah dicukur, cukur beberapa jam sebelum pemakaian atau pada malam sebelumnya.</li>
<li><strong>Keringkan kulit sepenuhnya</strong>. Jangan mengoleskan krim, minyak, parfum, atau deodoran sebelum pemakaian.</li>
<li><strong>Mulai di level 1–2</strong> selama 2–3 minggu pertama. Naikkan satu level saja jika pemakaian sebelumnya tidak meninggalkan reaksi yang berlangsung lama.</li>
<li><strong>Jangan menyinari berulang kali</strong> di titik yang sama dalam satu sesi. Tempelkan alat tegak 90° ke kulit dan pakai kacamata pelindung.</li>
<li><strong>Tenangkan kulit setelah pemakaian</strong>. Biarkan kulit dingin, lalu oleskan pelembap tanpa alkohol dan tanpa pewangi.</li>
</ol>"""),
           sec("Jadwal dan perawatan setelah pemakaian", """<ul>
<li><strong>4 minggu pertama:</strong> 3–4 kali per minggu (rekomendasi URMINE), lalu gunakan untuk perawatan saat bulu sudah semakin jarang. Jika kulit masih merah pada hari sesi berikutnya, lewati sesi itu dan biarkan kulit pulih.</li>
<li><strong>Perawatan kulit:</strong> hindari produk beralkohol, berpewangi, AHA, BHA, atau retinol selama 12–24 jam. Jangan scrub dan jangan masuk sauna.</li>
<li><strong>Sinar matahari:</strong> hindari sinar matahari 48 jam setelah pemakaian dan gunakan tabir surya SPF 30+.</li>
<li><strong>Jika kulit sedikit merah:</strong> kompres dingin atau oleskan gel lidah buaya tanpa pewangi.</li>
</ul>"""),
           sec("Segera hentikan jika", """<ul>
<li>Kulit melepuh, berair, terbakar, atau sakit yang tidak biasa</li>
<li>Merah dan perih lebih dari 24–48 jam, atau ada area kulit yang menjadi lebih gelap atau lebih terang</li>
<li>Ruam gatal yang menyebar setelah pemakaian</li>
</ul>
<p>Jika mengalami tanda-tanda ini, hentikan pemakaian dan periksakan ke dokter kulit.</p>"""),
           sec("Memilih alat URMINE untuk kulit sensitif", """<div class="table-scroll"><table><thead><tr><th>Model</th><th>Harga di Vietnam</th><th>Pendinginan dan fitur terkait</th></tr></thead><tbody>
<tr><td><a href="/products/trinity-i15-pro/">Trinity i15 Pro</a></td><td class="num">4.200.000 ₫</td><td>Safir 16,6 cm², dingin 2°C hingga 60 menit, level energi 1–5, mode wajah, tubuh, dan bikini, aplikasi CTONE untuk mencatat level yang dipakai</td></tr>
<tr><td><a href="/products/nova-p5/">Nova P5</a></td><td class="num">2.550.000 ₫</td><td>Safir 4–15°C, untuk tubuh, bikini, dan wajah, aplikasi CTONE</td></tr>
<tr><td><a href="/products/ice-cooling/">Ice Cooling</a></td><td class="num">1.550.000 ₫</td><td>Pendinginan logam 5–15°C (tanpa safir); bisa dipakai di seluruh tubuh, termasuk wajah, ketiak, dan bikini</td></tr>
</tbody></table></div>
<p>Harga dan spesifikasi dari <a href="https://urmine.shop">urmine.shop</a> (18/10/2026) adalah harga promo di Vietnam. Harga dalam rupiah dan distributor resmi di Indonesia belum dikonfirmasi. Sistem pendinginan membantu kulit lebih nyaman, tetapi tidak menggantikan uji tempel dan memulai dari level rendah. Semua model bergaransi 24 bulan jika dibeli melalui saluran resmi. Baca <a href="/manuals/">manual</a> sebelum pemakaian pertama.</p>
<p>Lihat juga: <a href="/markets/indonesia/ipl-face-guide/">Menghilangkan bulu wajah dan kumis dengan IPL di rumah</a> · <a href="/markets/indonesia/ipl-underarm-guide/">Menghilangkan bulu ketiak dengan IPL di rumah</a> · <a href="/markets/indonesia/ipl-budget-guide-2026/">Memilih alat IPL sesuai budget 2026</a> · <a href="/markets/indonesia/urmine-review/">Alat IPL URMINE bagus tidak?</a> · Bahasa Melayu: <a href="/markets/malaysia/ipl-sensitive-skin-guide/">IPL untuk kulit sensitif</a> · Bahasa Thai: <a href="/markets/thailand/ipl-sensitive-skin-guide/">กำจัดขน IPL สำหรับผิวแพ้ง่าย</a> · Bahasa Vietnam: <a href="/guides/triet-long-da-nhay-cam-ipl-tai-nha/">Triệt lông IPL cho da nhạy cảm</a></p>"""),
           sec("Jangan digunakan jika", "<ul><li>Sedang hamil atau menyusui.</li><li>Ada tato, tanda lahir gelap, tahi lalat gelap, luka, atau kulit iritasi di area tersebut.</li><li>Kulit terbakar matahari atau baru berjemur.</li><li>Sedang memakai obat yang membuat kulit sensitif terhadap cahaya, atau memiliki penyakit kulit: konsultasikan dulu ke dokter kulit.</li><li>Kulit sangat gelap, atau bulu pirang muda, merah, abu-abu, atau putih (IPL kurang efektif).</li></ul>")],
     faq=[("Apakah kulit sensitif boleh memakai alat IPL di rumah?", "Secara umum boleh, jika kulit tidak sedang meradang, iritasi, atau mengalami penyakit kulit yang aktif. Lakukan uji tempel di area kecil pada level terendah, tunggu 24 jam, dan mulai di level 1–2."),
          ("Kulit merah setelah IPL, apakah berbahaya?", "Kulit sedikit merah, hangat, dan hilang dalam beberapa jam adalah hal biasa. Jika merah dan perih lebih dari 24–48 jam, melepuh, atau warna kulit berubah, hentikan pemakaian dan periksakan ke dokter kulit."),
          ("Punya eksim atau psoriasis, boleh pakai IPL?", "Jangan memakai IPL pada kulit yang sedang mengalami eksim, psoriasis, atau peradangan. Konsultasikan ke dokter kulit lebih dulu dan gunakan hanya setelah kulit kembali normal."),
          ("Produk perawatan kulit apa yang harus dihindari setelah IPL?", "Hindari produk beralkohol, berpewangi, AHA, BHA, atau retinol selama 12–24 jam. Jangan scrub atau masuk sauna, hindari sinar matahari 48 jam, dan gunakan tabir surya SPF 30+."),
          ("Model URMINE mana yang cocok untuk kulit sensitif?", "URMINE Trinity i15 Pro (4.200.000 ₫ di Vietnam) memiliki safir 16,6 cm² dingin 2°C hingga 60 menit dan 5 level energi sehingga bisa mulai dari level rendah. URMINE Nova P5 (2.550.000 ₫) memiliki safir 4–15°C dengan harga lebih rendah. URMINE Ice Cooling memakai pendinginan logam 5–15°C tanpa safir.")])
