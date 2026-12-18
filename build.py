#!/usr/bin/env python3
"""Writes the Cam Group site: a home page and one page per app, in English and Vietnamese (under vi/).

All text lives here; the HTML files are generated and committed, so GitHub Pages serves them as they are.
Run: python3 build.py   (standard library only)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GITHUB = "https://github.com/vdqvinh2004"

# Text that appears on every page, per language.
UI = {
    "en": {
        "lang_name": "Tiếng Việt", "home": "Home", "skip": "Skip to content",
        "theme": "Appearance", "themes": ("Auto", "Light", "Dark"), "apps": "Apps", "download": "Download",
        "learn": "Learn more", "github": "GitHub", "source": "Source on GitHub", "all_releases": "All releases",
        "free": "Free and open source (MIT)", "needs": "Needs {min} or later on Apple silicon",
        "features": "What it does", "install": "Install", "privacy": "Privacy", "quick": "First steps",
        "install_intro": "{name} has no Apple Developer ID, so macOS blocks the first launch. You do these steps once; "
                         "later versions install from Settings › Updates.",
        "steps": [
            "Click <b>Download</b> above to get <code>{zip}-&lt;version&gt;-macos-arm64.dmg</code>.",
            "Open it. In the window that appears, drag <b>{name}</b> onto <b>Applications</b>.",
            "Open {name} <b>from Applications</b>, not from the disk image or Downloads: a copy opened elsewhere "
            "cannot update itself. macOS says it cannot verify the app: click <b>Done</b>, not <i>Move to Trash</i>.",
            "Open <b>System Settings › Privacy &amp; Security</b>, scroll down and click <b>Open Anyway</b> next to "
            "{name}. Confirm with your password, and {name} opens.",
        ],
        "terminal": "Or clear the block in Terminal",
        "verify": "Check the download first",
        "verify_text": "Every release's notes list the disk image's SHA-256. All Cam apps are signed with the Cam Group "
                       "certificate, named <i>CamLid Release Signing</i>.",
        "verify_cmd": "# must match the release notes",
        "footer": "Every app is free, open source and stays on your Mac.",
        "title_home": "Cam Group: small native apps for your Mac",
        "desc_home": "CamLid, CamNotch and CamFace: free, open-source menu bar apps for Apple silicon Macs.",
    },
    "vi": {
        "lang_name": "English", "home": "Trang chủ", "skip": "Tới nội dung",
        "theme": "Giao diện", "themes": ("Tự động", "Sáng", "Tối"), "apps": "Ứng dụng", "download": "Tải về",
        "learn": "Xem chi tiết", "github": "GitHub", "source": "Mã nguồn trên GitHub", "all_releases": "Mọi phiên bản",
        "free": "Miễn phí, mã nguồn mở (MIT)", "needs": "Cần {min} trở lên, chip Apple",
        "features": "Tính năng", "install": "Cài đặt", "privacy": "Quyền riêng tư", "quick": "Bắt đầu",
        "install_intro": "{name} không có Apple Developer ID nên macOS chặn lần mở đầu tiên. Bạn chỉ làm các bước "
                         "này một lần; các bản sau cài ngay trong Settings › Updates.",
        "steps": [
            "Bấm <b>Tải về</b> ở trên để lấy <code>{zip}-&lt;version&gt;-macos-arm64.dmg</code>.",
            "Mở file vừa tải. Trong cửa sổ hiện ra, kéo <b>{name}</b> vào <b>Applications</b>.",
            "Mở {name} <b>từ Applications</b>, không mở từ ổ đĩa ảo hay thư mục Downloads: bản mở ở chỗ khác "
            "không tự cập nhật được. macOS báo không xác minh được ứng dụng: bấm <b>Done</b>, đừng bấm <i>Move to Trash</i>.",
            "Mở <b>System Settings › Privacy &amp; Security</b>, kéo xuống, bấm <b>Open Anyway</b> cạnh {name} "
            "và nhập mật khẩu máy. {name} sẽ mở.",
        ],
        "terminal": "Hoặc gỡ chặn bằng Terminal",
        "verify": "Kiểm tra file tải về trước khi mở",
        "verify_text": "Ghi chú của mỗi phiên bản có SHA-256 của file .dmg. Mọi app Cam được ký bằng chứng chỉ của "
                       "Cam Group, tên <i>CamLid Release Signing</i>.",
        "verify_cmd": "# phải khớp với ghi chú phiên bản",
        "footer": "Mọi app đều miễn phí, mã nguồn mở và chạy hoàn toàn trên máy bạn.",
        "title_home": "Cam Group: ứng dụng nhỏ, thuần macOS cho máy Mac",
        "desc_home": "CamLid, CamNotch và CamFace: ứng dụng thanh menu miễn phí, mã nguồn mở cho Mac chip Apple.",
    },
}

HOME = {
    "en": {
        "h1": "Small Mac apps that do <em>one thing well</em>.",
        "apps_h": "The apps",
        "lead": "Native menu bar apps for Apple silicon Macs. Free, open source, and private: everything stays on your Mac.",
        "cta": "See the apps",
        "why": "Why Cam apps",
        "tiles": [
            ("Native macOS", "SwiftUI and AppKit, system fonts and colours, Light and Dark. They follow the macOS conventions instead of a web look."),
            ("Private by design", "No accounts, no analytics. The only network call most apps make is the update check to GitHub."),
            ("One family", "Every app is built on CamKit, a shared kit for Settings, menus, language and updates, so they look and behave alike."),
            ("Safe updates", "Each app looks for a new release once a day (you can turn that off). It installs only when you click Update and the checksum, the signature and the version all match."),
        ],
        "install_h": "About installing",
        "install_p": "Cam apps are signed with the Cam Group's own certificate, not an Apple Developer ID, so macOS asks you "
                     "to approve the first launch once. Each app page shows the four steps:",
    },
    "vi": {
        "h1": "Ứng dụng Mac nhỏ, <em>làm tốt một việc</em>.",
        "apps_h": "Các ứng dụng",
        "lead": "Ứng dụng thanh menu thuần macOS cho Mac chip Apple. Miễn phí, mã nguồn mở và riêng tư: mọi thứ ở lại trên máy bạn.",
        "cta": "Xem các ứng dụng",
        "why": "Vì sao chọn app Cam",
        "tiles": [
            ("Thuần macOS", "SwiftUI và AppKit, font và màu của hệ thống, Light và Dark. Theo đúng quy ước của macOS, không mang dáng web."),
            ("Riêng tư từ đầu", "Không tài khoản, không thu thập dữ liệu. Hầu hết app chỉ kết nối mạng để kiểm tra bản cập nhật trên GitHub."),
            ("Một gia đình", "Mọi app dùng chung CamKit cho Settings, menu, ngôn ngữ và cập nhật, nên trông và dùng giống nhau."),
            ("Cập nhật an toàn", "Mỗi app tự tìm bản mới mỗi ngày một lần (tắt được). Bản mới chỉ được cài khi bạn bấm Update và checksum, chữ ký, phiên bản đều khớp."),
        ],
        "install_h": "Về việc cài đặt",
        "install_p": "App Cam được ký bằng chứng chỉ riêng của Cam Group, không phải Apple Developer ID, nên macOS hỏi bạn "
                     "duyệt lần mở đầu tiên. Trang của mỗi app có đủ 4 bước:",
    },
}

APPS = [
    {
        "slug": "camlid", "name": "CamLid", "repo": "cam-lid", "icon": "camlid", "zip": "CamLid", "app": "CamLid.app",
        "min": "macOS 14",
        "tagline": {"en": "Close the lid. Your AI agents keep working.",
                    "vi": "Gập máy lại. Agent AI vẫn tiếp tục làm việc."},
        "summary": {"en": "Keeps your Mac awake, even with the lid closed, while it sees your AI coding agents work, and lets it sleep when they "
                          "finish. Heat, low battery or a pulled charger stops it first.",
                    "vi": "Giữ Mac thức, kể cả khi gập máy, trong lúc nó thấy agent AI viết code đang chạy, và cho máy ngủ khi chúng xong việc. "
                          "Máy nóng, pin yếu hay rút sạc thì nó dừng trước."},
        "shots": [
            ("camlid-dashboard.png", {"en": "CamLid Dashboard: an Auto session keeps the Mac awake while Orca works",
                                      "vi": "Dashboard CamLid: phiên Auto giữ Mac thức trong lúc Orca làm việc"},
             {"en": "Auto keeps the Mac awake while a chosen agent works.", "vi": "Auto giữ máy thức khi agent bạn chọn đang làm việc."}),
            ("camlid-agents.png", {"en": "Settings › Agents: agents and music sources that may delay sleep",
                                   "vi": "Settings › Agents: các agent và nguồn nhạc được phép hoãn giấc ngủ"},
             {"en": "Pick the agents that may keep it awake: 30+ terminal agents, editors and local models.",
              "vi": "Chọn agent được phép giữ máy thức: hơn 30 agent terminal, editor và model chạy local."}),
        ],
        # The three things CamLid is for; "features" below holds the rest.
        "pillars": {
            "en": [
                ("Keeps the Mac awake", "Auto keeps the Mac awake while your agent works, then lets it sleep 2 minutes after it "
                 "finishes. Timed keeps it awake for as long as you choose. A small helper, installed once, lets it keep going "
                 "with the lid closed, and the screen locks as you close it.", []),
                ("Knows when your agents work", "Claude Code, Codex, Cursor, Gemini CLI, Ollama and 30 more. CamLid only "
                 "watches them, it changes nothing in them, and only the agents you pick can keep the Mac awake.", []),
                ("Your agent can ask for it", "Turn on the CamLid skill in Settings and your AI agent can keep the Mac "
                 "awake by itself for a long build, test or download, and let it sleep again when that work is done.", []),
                ("Stops before anything goes wrong", "CamLid ends the session on its own, and tells you why, when:", [
                    ("It gets hot", "the Mac runs hot, or the battery reaches 45 °C with the lid closed, as in a bag. "
                     "It will not keep a closed Mac awake again until the battery cools down."),
                    ("The battery runs low", "below 20%. By default it only works on the charger, so unplugging stops it."),
                    ("It has run long enough", "2 hours at most, or 1 hour on battery."),
                    ("It cannot be sure", "if a sensor cannot be read, CamLid stops rather than guess."),
                    ("CamLid itself fails", "if it quits or crashes, your Mac goes back to sleeping as usual."),
                ]),
            ],
            "vi": [
                ("Giữ máy thức", "Auto giữ máy thức khi agent đang làm việc, xong việc 2 phút thì cho máy ngủ. Timed giữ "
                 "máy thức bao lâu tuỳ bạn chọn. Một helper nhỏ, cài một lần, giúp máy chạy tiếp khi gập, và màn hình tự "
                 "khoá khi bạn gập máy.", []),
                ("Biết khi nào agent đang làm việc", "Claude Code, Codex, Cursor, Gemini CLI, Ollama và hơn 30 agent khác. "
                 "CamLid chỉ quan sát, không thay đổi gì trong chúng, và chỉ agent bạn chọn mới được giữ máy thức.", []),
                ("Agent tự xin giữ máy thức", "Bật CamLid skill trong Settings là agent AI có thể tự giữ máy thức "
                 "khi chạy build, test hay tải file lâu, và cho máy ngủ lại khi việc đó xong.", []),
                ("Tự dừng trước khi có chuyện", "CamLid tự kết thúc phiên, và cho bạn biết lý do, khi:", [
                    ("Máy nóng", "máy chạy nóng, hoặc pin lên 45 °C khi đang gập, như lúc để trong balo. Nó sẽ không "
                     "giữ máy gập thức nữa cho tới khi pin nguội."),
                    ("Pin yếu", "dưới 20%. Mặc định chỉ chạy khi cắm sạc, nên rút sạc là dừng."),
                    ("Chạy đủ lâu", "tối đa 2 giờ, hoặc 1 giờ khi chạy pin."),
                    ("Không chắc chắn", "nếu không đọc được cảm biến, CamLid dừng chứ không đoán."),
                    ("Chính CamLid gặp lỗi", "nếu nó thoát hay bị lỗi, máy lại ngủ như bình thường."),
                ]),
            ],
        },
        "features": {
            "en": [
                ("Notifications", "When work finishes or a stop is near, also to your phone through ntfy or Telegram (opt-in)."),
                ("Shortcuts", "Start and stop from the ⌃⌥⌘K shortcut or the Shortcuts app; a command line for scripts too."),
            ],
            "vi": [
                ("Thông báo", "Khi agent xong việc hoặc sắp phải dừng, gửi cả tới điện thoại qua ntfy hoặc Telegram (tuỳ chọn)."),
                ("Phím tắt", "Bật tắt bằng phím ⌃⌥⌘K hoặc app Phím tắt; có cả dòng lệnh cho ai viết script."),
            ],
        },
        "warn": {"en": ("Tested on one Mac", "Closed lid is qualified on a Mac17,3 with macOS 26A434. On other Macs it stays off until you choose "
                        "<i>Allow on this untested Mac</i> in Settings › Closed Lid."),
                 "vi": ("Mới thử trên một máy", "Chế độ gập máy đã kiểm chứng trên Mac17,3 với macOS 26A434. Ở máy khác, nó tắt cho tới khi "
                        "bạn chọn <i>Allow on this untested Mac</i> trong Settings › Closed Lid.")},
        "quick": {
            "en": ["Click the CamLid icon in the menu bar.", "Settings › Closed Lid: <b>Install helper…</b>, then turn on <b>Keep awake with the lid closed</b>.",
                   "Settings › Agents: pick the agents that may keep the Mac awake.", "In the Dashboard, click <b>Auto</b> or <b>Timed</b>."],
            "vi": ["Bấm icon CamLid trên thanh menu.", "Settings › Closed Lid: bấm <b>Install helper…</b>, rồi bật <b>Keep awake with the lid closed</b>.",
                   "Settings › Agents: chọn agent được phép giữ máy thức.", "Trong Dashboard, bấm <b>Auto</b> hoặc <b>Timed</b>."],
        },
        "privacy": {
            "en": "History stays on the Mac and never holds prompts, code or transcripts. The only network use is the daily update check, which you can turn off, and phone alerts if you turn them on.",
            "vi": "Lịch sử ở lại trên máy và không bao giờ lưu prompt, code hay transcript. Kết nối mạng chỉ để kiểm tra cập nhật mỗi ngày (tắt được), và gửi thông báo tới điện thoại nếu bạn bật.",
        },
    },
    {
        "slug": "camnotch", "name": "CamNotch", "repo": "cam-notch", "icon": "camnotch", "zip": "CamNotch", "app": "CamNotch.app",
        "min": "macOS 15",
        "tagline": {"en": "Your MacBook notch, alive.", "vi": "Phần notch của MacBook, sống động."},
        "summary": {"en": "Turns the notch into a Dynamic Island: live activities beside the camera, a bubble for the next one, and system notices.",
                    "vi": "Biến notch thành Dynamic Island: live activity cạnh camera, bubble cho hoạt động tiếp theo, và thông báo hệ thống."},
        "hero_shot": ("camnotch-island.png", {"en": "The island shows a FaceTime call; a bubble beside it shows a screen recording, +1 more",
                                              "vi": "Island hiện cuộc gọi FaceTime; bubble bên cạnh hiện đang ghi màn hình, +1 hoạt động nữa"}),
        "shots": [
            ("camnotch-live.png", {"en": "The Live page: a call, a screen recording and a download at 62%",
                                   "vi": "Trang Live: cuộc gọi, ghi màn hình và file đang tải 62%"},
             {"en": "Live: calls, recording and transfers together.", "vi": "Live: cuộc gọi, ghi màn hình và file đang tải cùng lúc."}),
            ("camnotch-calendar.png", {"en": "The calendar page: the current meeting with 20 min left",
                                       "vi": "Trang lịch: cuộc họp đang diễn ra, còn 20 phút"},
             {"en": "The event under way, with the time left.", "vi": "Sự kiện đang diễn ra và thời gian còn lại."}),
            ("camnotch-notice.png", {"en": "A notice: AirPods Pro connected, battery 76%", "vi": "Thông báo: AirPods Pro đã kết nối, pin 76%"},
             {"en": "Device notices with their battery.", "vi": "Thông báo thiết bị kèm mức pin."}),
        ],
        "pillars": {
            "en": [
                ("What's going on, at a glance", "The black area around the camera shows what matters right now: the song "
                 "playing, a call or a screen recording with its timer, a download, your next meeting. A second one waits in "
                 "a small bubble beside it.", []),
                ("Open it for more", "Point at it to open it: play, pause and skip, join the meeting, pick up files you "
                 "dropped there, see the weather. Move away and it tucks back.", []),
                ("Quick notices", "Volume, brightness, AirPods connecting with their battery, the charger plugged in, Focus "
                 "turned on: each shows for a moment, then gets out of the way.", []),
            ],
            "vi": [
                ("Xem nhanh điều đang diễn ra", "Vùng đen quanh camera hiện điều quan trọng lúc này: bài hát đang phát, "
                 "cuộc gọi hay đang ghi màn hình kèm thời gian, file đang tải, cuộc họp sắp tới. Việc thứ hai chờ trong "
                 "một bong bóng nhỏ bên cạnh.", []),
                ("Mở ra để xem thêm", "Rê chuột vào là mở: phát, dừng, chuyển bài, vào cuộc họp, lấy lại file bạn thả "
                 "vào đó, xem thời tiết. Rời chuột là nó thu gọn lại.", []),
                ("Thông báo gọn", "Âm lượng, độ sáng, AirPods kết nối kèm mức pin, cắm sạc, bật Focus: mỗi thứ hiện "
                 "một lát rồi tự ẩn.", []),
            ],
        },
        "features": {
            "en": [
                ("Calls on time", "A FaceTime or iPhone call shows the same timer as FaceTime, and Calling… until the other side "
                 "answers. Needs the Accessibility permission."),
                ("Lock Screen widgets", "The player, batteries, Focus, weather and your next event below the clock (optional)."),
                ("Out of the way in full screen", "Hides while a video or an app fills the screen."),
                ("English and Tiếng Việt", "Follows your Mac's language, or pick one in Settings."),
            ],
            "vi": [
                ("Giờ gọi chính xác", "Cuộc gọi FaceTime hay qua iPhone hiện đúng giờ như FaceTime, và Đang gọi… cho tới khi "
                 "bên kia bắt máy. Cần quyền Trợ năng."),
                ("Widget màn hình khoá", "Trình phát, pin, Focus, thời tiết và sự kiện tới, dưới đồng hồ (tuỳ chọn)."),
                ("Tự ẩn khi toàn màn hình", "Ẩn đi khi video hay ứng dụng chiếm toàn màn hình."),
                ("English và Tiếng Việt", "Theo ngôn ngữ của máy, hoặc chọn trong Settings."),
            ],
        },
        "warn": None,
        "quick": None,
        "privacy": {
            "en": "Nothing leaves the Mac except the daily update check, which you can turn off, and, with Weather on, your location rounded to about 1 km, sent to Open-Meteo. Calendar notices carry counts, not event names.",
            "vi": "Không có gì rời khỏi máy, trừ việc kiểm tra cập nhật mỗi ngày (tắt được) và, khi bật Thời tiết, vị trí làm tròn khoảng 1 km gửi tới Open-Meteo. Thông báo lịch chỉ có số lượng, không có tên sự kiện.",
        },
    },
    {
        "slug": "camface", "name": "CamFace", "repo": "cam-face", "icon": "camface", "zip": "CamFace", "app": "CamFace.app",
        "min": "macOS 15",
        "tagline": {"en": "Look at your Mac. It unlocks.", "vi": "Nhìn vào Mac. Máy tự mở khoá."},
        "summary": {"en": "Unlocks your own Mac with your face through the built-in camera, the way Face ID unlocks an iPhone. Everything stays on the Mac.",
                    "vi": "Mở khoá Mac của bạn bằng khuôn mặt qua camera có sẵn, giống Face ID trên iPhone. Mọi thứ ở lại trên máy."},
        "shots": [],
        "pillars": {
            "en": [
                ("Unlocks when you look", "Open the lid or wake the Mac and look at the screen. CamFace recognizes you "
                 "and unlocks, with no typing.", []),
                ("Hard to fool with a photo", "It needs three clear looks in a row and a blink or a small turn of your head, "
                 "and it refuses a photo or a phone held up to the camera.", []),
                ("Your password stays safe", "It is kept in your Mac's own keychain and typed only into the lock screen. "
                 "After 3 failed tries or a restart, face unlock waits until you type your password once. No photos are "
                 "kept.", []),
            ],
            "vi": [
                ("Nhìn là mở", "Mở nắp hoặc đánh thức máy rồi nhìn vào màn hình. CamFace nhận ra bạn và mở khoá, "
                 "không cần gõ gì.", []),
                ("Khó lừa bằng ảnh", "Nó cần ba lần nhìn rõ liên tiếp cùng một cái chớp mắt hoặc xoay đầu nhẹ, và từ chối "
                 "ảnh chụp hay điện thoại giơ trước camera.", []),
                ("Mật khẩu được giữ an toàn", "Mật khẩu nằm trong kho khoá riêng của máy Mac và chỉ được gõ vào màn "
                 "hình khoá. Sau 3 lần nhận diện không khớp hoặc khi khởi động lại, face unlock chờ bạn gõ mật khẩu "
                 "một lần. Không lưu ảnh nào.", []),
            ],
        },
        "features": {
            "en": [
                ("Tells you what to do", "While it looks, the lock screen badge says when to move closer, centre your face, add light or blink."),
                ("Stays out of the way", "A small menu bar icon you can hide, a small badge on the lock screen while it looks, and it can start with your Mac."),
                ("English and Tiếng Việt", "Follows your Mac's language."),
            ],
            "vi": [
                ("Nhắc bạn cần làm gì", "Khi đang quét, huy hiệu trên màn hình khoá nhắc bạn lại gần hơn, đưa mặt vào giữa, thêm ánh sáng hoặc chớp mắt."),
                ("Không chiếm chỗ", "Một icon nhỏ trên thanh menu (ẩn được), một huy hiệu nhỏ trên màn hình khoá khi đang quét, và có thể tự chạy cùng máy."),
                ("English và Tiếng Việt", "Theo ngôn ngữ của máy."),
            ],
        },
        "warn": {"en": ("Not Face ID", 'A normal camera has no depth sensor: a photo or an obvious phone screen is blocked, but a video or a mask can get through. '
                        'Read <a href="https://github.com/vdqvinh2004/cam-face/blob/main/SECURITY.md">SECURITY.md</a> first and use it only on your own Mac.'),
                 "vi": ("Không phải Face ID", 'Camera thường không có cảm biến độ sâu: ảnh chụp hay màn hình điện thoại bị chặn, nhưng video hoặc mặt nạ có thể lọt qua. '
                        'Đọc <a href="https://github.com/vdqvinh2004/cam-face/blob/main/SECURITY.md">SECURITY.md</a> trước và chỉ dùng trên máy của bạn.')},
        "quick": {
            "en": ["Allow the <b>camera</b> and <b>Accessibility</b> (to type the password).", "The face model downloads on first launch. Then <b>Enroll Face</b>.",
                   "Settings › Password: type your Mac password and click <b>Check and Save</b>.", "Turn on <b>Unlock with your face</b>, then <b>Lock Screen to Try</b>."],
            "vi": ["Cho phép <b>camera</b> và <b>Accessibility</b> (để gõ mật khẩu).", "Model khuôn mặt tự tải ở lần mở đầu. Sau đó bấm <b>Enroll Face</b>.",
                   "Settings › Password: nhập mật khẩu máy và bấm <b>Check and Save</b>.", "Bật <b>Unlock with your face</b>, rồi bấm <b>Lock Screen to Try</b>."],
        },
        "privacy": {
            "en": "No images are stored. Face samples and the password live in your login Keychain. Network use: the daily update check, which you can turn off, and the one-time model download, all to github.com.",
            "vi": "Không lưu ảnh. Mẫu khuôn mặt và mật khẩu nằm trong Keychain. Kết nối mạng: kiểm tra cập nhật mỗi ngày (tắt được) và tải model một lần, đều tới github.com.",
        },
    },
]


# The "Try it" demo on each app page: strings for assets/playground.js, which draws it. Wording follows each app's
# own English and Vietnamese strings where the app has them.
PLAYGROUND = {
    "camnotch": {
        "en": {
            "h": "Try it", "intro": "Turn activities on and watch the island. Hover over the notch, or focus it and press Enter, to open it. "
                                    "A simplified demo: the app follows what macOS reports.",
            "acts_h": "Activities", "notices_h": "Notices", "toggle": "Open the island", "close": "Close the island",
            "acts": {"music": "Music", "call": "FaceTime call", "recording": "Screen recording", "download": "Download", "event": "Meeting now"},
            "notices": {"power": "Plug in the charger", "airpods": "Connect AirPods", "volume": "Volume up", "focus": "Turn on Focus"},
            "facetime": "FaceTime", "video_call": "Video call", "recording": "Recording", "started": "Started {t}",
            "file": "CamNotch-1.2.3.zip", "downloading": "Downloading", "finished": "Download finished",
            "event": "Design review", "calendar": "Work", "left": "{n} min left", "open_cal": "Open Calendar",
            "track": "Late Night Drive", "artist": "Cam Radio", "prev": "Previous track", "play": "Play", "pause": "Pause", "next": "Next track",
            "power": "Power connected", "airpods": "AirPods Pro", "focus": "Focus", "on": "On", "volume": "Volume",
            "live": "Live", "nothing": "Nothing playing", "nothing_d": "Play something in any app and it shows here.",
            "page": "Page {n}",
        },
        "vi": {
            "h": "Dùng thử", "intro": "Bật các hoạt động và xem island thay đổi. Rê chuột vào notch, hoặc chọn nó rồi nhấn Enter, để mở. "
                                     "Bản mô phỏng rút gọn: app thật theo các sự kiện macOS báo.",
            "acts_h": "Hoạt động", "notices_h": "Thông báo", "toggle": "Mở island", "close": "Đóng island",
            "acts": {"music": "Nghe nhạc", "call": "Gọi FaceTime", "recording": "Ghi màn hình", "download": "Tải file", "event": "Cuộc họp"},
            "notices": {"power": "Cắm sạc", "airpods": "Kết nối AirPods", "volume": "Tăng âm lượng", "focus": "Bật Tập trung"},
            "facetime": "FaceTime", "video_call": "Gọi video", "recording": "Đang ghi", "started": "Bắt đầu {t}",
            "file": "CamNotch-1.2.3.zip", "downloading": "Đang tải về", "finished": "Đã tải xong",
            "event": "Họp nhóm thiết kế", "calendar": "Công việc", "left": "còn {n} phút", "open_cal": "Mở Lịch",
            "track": "Late Night Drive", "artist": "Cam Radio", "prev": "Bài trước", "play": "Phát", "pause": "Tạm dừng", "next": "Bài tiếp theo",
            "power": "Đã cắm sạc", "airpods": "AirPods Pro", "focus": "Tập trung", "on": "Bật", "volume": "Âm lượng",
            "live": "Đang diễn ra", "nothing": "Không có gì đang phát", "nothing_d": "Phát nội dung trong bất kỳ ứng dụng nào để hiện ở đây.",
            "page": "Trang {n}",
        },
    },
    "camlid": {
        "en": {
            "h": "Try it", "intro": "Start a session, let an agent work, close the lid. A simplified demo with the default settings: "
                                    "closed lid set up, Sleep when done after 2 minutes (counted faster here), sessions only on the charger.",
            "controls": "The Mac", "agent_start": "Start a Claude Code task", "agent_stop": "Finish the task",
            "lid_close": "Close the lid", "lid_open": "Open the lid", "unplug": "Unplug the charger", "plug": "Plug in the charger",
            "heat": "Heat the battery to 45 °C", "cool": "Cool the battery",
            "ready": "Ready", "waiting": "Waiting for agents", "protected": "Protected", "grace": "Waiting after work", "stopped": "Stopped — safety",
            "auto": "Auto", "timed": "Timed", "sleep_done": "Sleep when done", "after": "After 2 min", "in": "In {t}",
            "working": "1 working", "idle": "idle", "open": "Open", "closed": "Closed",
            "awake": "Awake", "asleep": "Asleep", "dashboard": "CamLid Dashboard", "mac": "The Mac",
            "dash_closed": "Lid closed: open it to change the mode.",
            "why": {
                "none_open": "No session: macOS sleeps on its own schedule.",
                "none_closed": "No session: the Mac sleeps when the lid closes, as usual.",
                "wait_open": "Auto waits for a picked agent to work. None is working yet, so nothing is held.",
                "wait_closed": "Auto waits for a picked agent to work. None is working, so the Mac sleeps.",
                "work_open": "Claude Code is working: CamLid keeps the Mac awake.",
                "work_closed": "Claude Code is working: CamLid keeps the closed Mac awake and locks the screen.",
                "grace": "The work ended. Sleep when done: the Mac may sleep in {t}.",
                "timed": "Timed: awake for 45 min, whatever the agents do.",
                "unplugged": "Stopped by safety: the charger was unplugged. Sessions run only on the charger by default.",
                "refused": "Plug in the charger to start: sessions run only on the charger by default.",
                "ended_open": "Sleep when done: the work ended, so the session ended. macOS sleeps on its own schedule again.",
                "ended_closed": "Sleep when done: the work ended, so the session ended and the closed Mac sleeps.",
                "heat": "Stopped by safety: the battery reached 45 °C with the lid closed. Closed lid stays refused until it is below 40 °C.",
            },
        },
        "vi": {
            "h": "Dùng thử", "intro": "Bắt đầu một phiên, cho agent chạy, rồi gập máy. Bản mô phỏng rút gọn với cài đặt mặc định: "
                                     "đã thiết lập gập máy, Ngủ khi xong sau 2 phút (ở đây đếm nhanh hơn), phiên chỉ chạy khi đang sạc.",
            "controls": "Máy Mac", "agent_start": "Chạy một task Claude Code", "agent_stop": "Task xong",
            "lid_close": "Gập máy", "lid_open": "Mở máy", "unplug": "Rút sạc", "plug": "Cắm sạc",
            "heat": "Pin nóng tới 45 °C", "cool": "Làm mát pin",
            "ready": "Sẵn sàng", "waiting": "Đang chờ tác nhân", "protected": "Được bảo vệ", "grace": "Đang chờ sau khi làm việc", "stopped": "Đã dừng — an toàn",
            "auto": "Tự động", "timed": "Hẹn giờ", "sleep_done": "Ngủ khi xong", "after": "Sau 2 phút", "in": "Còn {t}",
            "working": "1 đang chạy", "idle": "rảnh", "open": "Mở", "closed": "Đóng",
            "awake": "Đang thức", "asleep": "Đang ngủ", "dashboard": "Dashboard CamLid", "mac": "Máy Mac",
            "dash_closed": "Máy đang gập: mở máy để đổi chế độ.",
            "why": {
                "none_open": "Chưa có phiên: macOS ngủ theo lịch riêng của nó.",
                "none_closed": "Chưa có phiên: gập máy là máy ngủ, như bình thường.",
                "wait_open": "Tự động chờ một agent đã chọn bắt đầu chạy. Chưa có agent nào chạy nên chưa giữ gì.",
                "wait_closed": "Tự động chờ một agent đã chọn bắt đầu chạy. Không có agent nào chạy nên máy ngủ.",
                "work_open": "Claude Code đang chạy: CamLid giữ máy thức.",
                "work_closed": "Claude Code đang chạy: CamLid giữ máy thức khi gập và khoá màn hình.",
                "grace": "Agent đã xong việc. Ngủ khi xong: máy được ngủ sau {t}.",
                "timed": "Hẹn giờ: thức trong 45 phút, bất kể agent làm gì.",
                "unplugged": "Dừng vì an toàn: sạc bị rút. Mặc định phiên chỉ chạy khi đang sạc.",
                "refused": "Cắm sạc để bắt đầu: mặc định phiên chỉ chạy khi đang sạc.",
                "ended_open": "Ngủ khi xong: agent đã xong nên phiên kết thúc. macOS lại ngủ theo lịch riêng.",
                "ended_closed": "Ngủ khi xong: agent đã xong nên phiên kết thúc, máy đang gập nên ngủ.",
                "heat": "Dừng vì an toàn: pin đạt 45 °C khi gập máy. Chế độ gập máy bị từ chối tới khi pin dưới 40 °C.",
            },
        },
    },
    "camface": {
        "en": {
            "h": "Try it", "intro": "Pick who is in front of the Mac, then wake it. A simulation: this page never uses your camera.",
            "who_h": "In front of the camera", "who": {"you": "You", "other": "Someone else", "photo": "A photo of you", "nobody": "Nobody"},
            "actions_h": "Actions", "wake": "Wake the Mac", "lock": "Lock again", "restart": "Restart the Mac", "type": "Type the password",
            "user": "You", "enter": "Enter Password", "lockscreen": "Lock Screen", "unlocked": "Unlocked",
            "asleep": "Asleep. Wake the Mac to start a scan.",
            "scanning": "Scanning", "frame": "Your face: frame {n} of 3", "blink": "Matched. Blink or turn your head a little.",
            "typing": "Recognized, typing password", "no_face": "No face seen. Look at the camera.",
            "other": "Not the enrolled face. Failed match {n} of 3.", "photo": "This looks like a photo or a screen. Failed match {n} of 3.",
            "paused_fail": "Paused after 3 failed matches. Unlock once with the password to turn it back on.",
            "paused_restart": "Paused because the Mac restarted. Unlock once with the password to turn it back on.",
            "by_password": "Unlocked with the password. Face unlock is back on.",
        },
        "vi": {
            "h": "Dùng thử", "intro": "Chọn ai đang ngồi trước máy, rồi đánh thức Mac. Đây là mô phỏng: trang này không bao giờ dùng camera của bạn.",
            "who_h": "Trước camera", "who": {"you": "Bạn", "other": "Người khác", "photo": "Ảnh chụp của bạn", "nobody": "Không ai"},
            "actions_h": "Thao tác", "wake": "Đánh thức Mac", "lock": "Khoá lại", "restart": "Khởi động lại", "type": "Gõ mật khẩu",
            "user": "Bạn", "enter": "Nhập mật khẩu", "lockscreen": "Màn hình khoá", "unlocked": "Đã mở khóa",
            "asleep": "Máy đang ngủ. Đánh thức Mac để bắt đầu quét.",
            "scanning": "Đang quét", "frame": "Khuôn mặt của bạn: khung {n}/3", "blink": "Đã khớp. Hãy chớp mắt hoặc xoay nhẹ đầu.",
            "typing": "Đã nhận ra, đang gõ mật khẩu", "no_face": "Không thấy mặt. Hãy nhìn vào camera.",
            "other": "Không phải khuôn mặt đã đăng ký. Không khớp lần {n}/3.", "photo": "Trông như ảnh chụp hoặc màn hình. Không khớp lần {n}/3.",
            "paused_fail": "Tạm dừng sau 3 lần không khớp. Mở khóa bằng mật khẩu một lần để bật lại.",
            "paused_restart": "Tạm dừng vì máy vừa khởi động lại. Mở khóa bằng mật khẩu một lần để bật lại.",
            "by_password": "Đã mở khóa bằng mật khẩu. Mở khóa bằng khuôn mặt đã bật lại.",
        },
    },
}


def rel(depth):
    return "../" * depth


def webp_size(name):
    """Width and height of a WebP in assets/img, so images reserve their space before they load."""
    b = (ROOT / "assets" / "img" / name).read_bytes()
    kind = b[12:16]
    if kind == b"VP8 ":
        return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if kind == b"VP8L":
        bits = int.from_bytes(b[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if kind == b"VP8X":
        return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
    raise ValueError(f"not a WebP: {name}")


def picture(prefix, name, alt, cls="", lazy=True, pair=True):
    """One screenshot; when a `-light` capture sits beside it, the light theme shows that one instead."""
    extra = ' loading="lazy" decoding="async"' if lazy else ""
    light = name.replace(".webp", "-light.webp")
    if pair and (ROOT / "assets" / "img" / light).exists():
        return (picture(prefix, light, alt, f"{cls} only-light".strip(), lazy, False)
                + picture(prefix, name, alt, f"{cls} only-dark".strip(), lazy, False))
    w, h = webp_size(name)
    klass = f' class="{cls}"' if cls else ""
    return f'<img{klass} src="{prefix}assets/img/{name}" alt="{alt}" width="{w}" height="{h}"{extra}>'


def icon(app, prefix, size, cls="icon"):
    """Both appearances of the icon; CSS shows the one matching the chosen or system theme."""
    base = f"{prefix}assets/img/{app['icon']}-icon"
    alt = f"{app['name']} icon"
    return (f'<span class="{cls}">'
            f'<img class="only-light" src="{base}-light.webp" alt="{alt}" width="{size}" height="{size}">'
            f'<img class="only-dark" src="{base}-dark.webp" alt="{alt}" width="{size}" height="{size}"></span>')


def download_button(app, lang, cls="btn primary"):
    t = UI[lang]
    return (f'<a class="{cls}" data-repo="vdqvinh2004/{app["repo"]}" href="{GITHUB}/{app["repo"]}/releases/latest">'
            f'{t["download"]} <small data-version></small></a>')


THEME_ICONS = {
    "auto": '<circle cx="8" cy="8" r="5.5"/><path d="M8 2.5a5.5 5.5 0 0 1 0 11z" fill="currentColor"/>',
    "light": '<circle cx="8" cy="8" r="2.8"/><path d="M8 1.4v1.7M8 12.9v1.7M1.4 8h1.7M12.9 8h1.7M3.3 3.3l1.2 1.2M11.5 11.5l1.2 1.2M3.3 12.7l1.2-1.2M11.5 4.5l1.2-1.2"/>',
    "dark": '<path d="M13.2 9.7A5.6 5.6 0 0 1 6.3 2.8a5.6 5.6 0 1 0 6.9 6.9z"/>',
}


def theme_switch(lang):
    t = UI[lang]
    buttons = "".join(
        f'<button type="button" data-theme-choice="{key}" aria-pressed="{"true" if key == "auto" else "false"}" title="{label}">'
        f'<svg viewBox="0 0 16 16" aria-hidden="true">{THEME_ICONS[key]}</svg><span class="sr">{label}</span></button>'
        for key, label in zip(("auto", "light", "dark"), t["themes"]))
    return f'<div class="theme" role="group" aria-label="{t["theme"]}">{buttons}</div>'


def favicon(prefix, app):
    """The Cam Group mark on shared pages; on an app page, that app's own icon in the system appearance."""
    if app is None:
        return f'<link rel="icon" href="{prefix}assets/img/favicon.svg" type="image/svg+xml">'
    base = f"{prefix}assets/img/{app['icon']}-favicon"
    return (f'<link rel="icon" href="{base}-light.png" media="(prefers-color-scheme: light)">\n'
            f'<link rel="icon" href="{base}-dark.png" media="(prefers-color-scheme: dark)">\n'
            f'<link rel="apple-touch-icon" href="{base}-light.png">')


def page(lang, path, title, description, body, current=None, app=None):
    """path: the page's folder relative to the language root ('' or 'camlid/')."""
    t = UI[lang]
    depth = path.count("/") + (1 if lang == "vi" else 0)
    prefix = rel(depth)
    home = prefix + ("vi/" if lang == "vi" else "")
    other = prefix + ("" if lang == "vi" else "vi/") + path
    other_lang = "en" if lang == "vi" else "vi"
    here = ' aria-current="page"'
    extra_js = f'\n<script src="{prefix}assets/playground.js" defer></script>' if app else ""
    nav = "".join(f'<a href="{home}{a["slug"]}/"{here if current == a["slug"] else ""}>{a["name"]}</a>' for a in APPS)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta name="theme-color" content="#fbfaf8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111113" media="(prefers-color-scheme: dark)">
<script>try{{var c=localStorage.getItem("cam-theme");if(c==="light"||c==="dark")document.documentElement.dataset.theme=c}}catch(e){{}}</script>
{favicon(prefix, app)}
<link rel="stylesheet" href="{prefix}assets/style.css">
<link rel="alternate" hreflang="{other_lang}" href="{other}">
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="site"><div class="wrap">
<a class="brand" href="{home}"><span class="dot" aria-hidden="true"></span>Cam Group</a>
<nav aria-label="{t['apps']}">{nav}<a href="{GITHUB}">{t['github']}</a></nav>
<div class="tools">{theme_switch(lang)}<a class="lang" href="{other}" hreflang="{other_lang}" lang="{other_lang}">{t['lang_name']}</a></div>
</div></header>
<main id="main">
{body}
</main>
<footer class="site"><div class="wrap">
<span>© 2026 Cam Group · {t['footer']}</span>
<span>{" · ".join(f'<a href="{GITHUB}/{a["repo"]}">{a["name"]}</a>' for a in APPS)} · <a href="{GITHUB}/cam-kit">CamKit</a></span>
</div></footer>
<script src="{prefix}assets/theme.js" defer></script>
<script src="{prefix}assets/release.js" defer></script>{extra_js}
</body>
</html>
"""


def home_page(lang):
    t, h = UI[lang], HOME[lang]
    prefix = rel(1 if lang == "vi" else 0)
    home = prefix + ("vi/" if lang == "vi" else "")
    cards = "".join(f"""
<article class="card">
{icon(a, prefix, 72)}
<h3><a href="{home}{a['slug']}/">{a['name']}</a></h3>
<p class="tagline">{a['tagline'][lang]}</p>
<p>{a['summary'][lang]}</p>
<div class="actions"><a class="btn ghost" href="{home}{a['slug']}/" aria-label="{t['learn']}: {a['name']}">{t['learn']}</a>{download_button(a, lang)}</div>
</article>""" for a in APPS)
    art = "".join(icon(a, prefix, 128, f"icon art-{n}") for n, a in enumerate(APPS))
    why = "".join(f'<div><h3>{x}</h3><p>{y}</p></div>' for x, y in h["tiles"])
    links = " · ".join(f'<a href="{home}{a["slug"]}/#install">{a["name"]}</a>' for a in APPS)
    body = f"""<div class="wrap">
<section class="hero">
<div class="hero-text">
<h1>{h['h1']}</h1>
<p class="lead">{h['lead']}</p>
<div class="actions"><a class="btn primary" href="#apps">{h['cta']}</a><a class="btn ghost" href="{GITHUB}">{t['github']}</a></div>
</div>
<div class="hero-art" aria-hidden="true">{art}</div>
</section>
<section id="apps" aria-labelledby="apps-h"><h2 id="apps-h">{h['apps_h']}</h2><div class="cards">{cards}</div></section>
<section><h2>{h['why']}</h2><div class="why">{why}</div></section>
<section class="band"><h2>{h['install_h']}</h2><p>{h['install_p']} {links}</p></section>
</div>"""
    return page(lang, "", t["title_home"], t["desc_home"], body)


def playground(lang, a):
    """The interactive demo; assets/playground.js draws it from these strings."""
    pg = PLAYGROUND[a["slug"]][lang]
    data = json.dumps(pg, ensure_ascii=False).replace("</", "<\\/")
    return (f'<section id="try" class="pg-section" aria-labelledby="try-h"><h2 id="try-h">{pg["h"]}</h2>'
            f'<p class="pg-intro">{pg["intro"]}</p>'
            f'<div class="pg pg-{a["slug"]}" data-pg="{a["slug"]}"><noscript>JavaScript is needed for this demo.</noscript></div>'
            f'<script type="application/json" id="pg-text">{data}</script></section>')


def app_page(lang, a):
    t = UI[lang]
    prefix = rel(1 + (1 if lang == "vi" else 0))
    fmt = {"name": a["name"], "app": a["app"], "zip": a["zip"], "min": a["min"]}
    hero_shot = ""
    if a.get("hero_shot"):
        img, alt = a["hero_shot"]
        hero_shot = f'<figure class="hero-shot">{picture(prefix, img.replace(".png", ".webp"), alt[lang], lazy=False)}</figure>'
    shots = ""
    if a["shots"]:
        figures = "".join(f'<figure>{picture(prefix, img.replace(".png", ".webp"), alt[lang])}<figcaption>{cap[lang]}</figcaption></figure>'
                          for img, alt, cap in a["shots"])
        shots = f'<section><div class="shots">{figures}</div></section>'
    warn = ""
    if a["warn"]:
        head, text = a["warn"][lang]
        warn = f'<div class="warn" role="note"><strong>{head}</strong>{text}</div>'
    features = "".join(f"<li><b>{x}.</b> {y}</li>" for x, y in a["features"][lang])
    pillars = ""
    if a.get("pillars"):
        def pillar(head, text, items):
            more = "".join(f"<li><b>{x}:</b> {y}</li>" for x, y in items)
            return f'<div class="pillar"><h3>{head}</h3><p>{text}</p>{f"<ul>{more}</ul>" if more else ""}</div>'
        pillars = f'<div class="pillars">{"".join(pillar(*x) for x in a["pillars"][lang])}</div>'
    steps = "".join(f"<li>{s.format(**fmt)}</li>" for s in t["steps"])
    quick = ""
    if a["quick"]:
        quick = f'<h3>{t["quick"]}</h3><ol class="steps">{"".join(f"<li>{s}</li>" for s in a["quick"][lang])}</ol>'
    body = f"""<div class="wrap">
<section class="app-hero">
{icon(a, prefix, 150)}
<div>
<h1>{a['name']}</h1>
<p class="tagline">{a['tagline'][lang]}</p>
<p>{a['summary'][lang]}</p>
<div class="actions">{download_button(a, lang)}<a class="btn ghost" href="{GITHUB}/{a['repo']}">{t['source']}</a></div>
<div class="facts"><span>{t['needs'].format(**fmt)}</span><span>{t['free']}</span><a href="{GITHUB}/{a['repo']}/releases">{t['all_releases']}</a></div>
{warn}
</div>
</section>
{playground(lang, a)}
{hero_shot}
{shots}
<section><h2>{t['features']}</h2>{pillars}<ul class="features">{features}</ul></section>
<section id="install"><h2>{t['install']}</h2>
<p>{t['install_intro'].format(**fmt)}</p>
<div class="actions">{download_button(a, lang)}</div>
<ol class="steps">{steps}</ol>
<details><summary>{t['terminal']}</summary><pre><code>xattr -dr com.apple.quarantine /Applications/{a['app']}</code></pre></details>
<details><summary>{t['verify']}</summary><p>{t['verify_text']}</p>
<pre><code>shasum -a 256 ~/Downloads/{a['zip']}-*-macos-arm64.dmg   {t['verify_cmd']}
codesign -dv --verbose=2 /Applications/{a['app']} 2&gt;&amp;1 | grep Authority</code></pre></details>
{quick}
</section>
<section><h2>{t['privacy']}</h2><p>{a['privacy'][lang]}</p></section>
</div>"""
    title = f"{a['name']}: {a['tagline'][lang]}"
    return page(lang, f"{a['slug']}/", title, a["summary"][lang], body, current=a["slug"], app=a)


def main():
    for lang in ("en", "vi"):
        base = ROOT / ("vi" if lang == "vi" else "")
        base.mkdir(exist_ok=True)
        (base / "index.html").write_text(home_page(lang), encoding="utf-8")
        for a in APPS:
            (base / a["slug"]).mkdir(exist_ok=True)
            (base / a["slug"] / "index.html").write_text(app_page(lang, a), encoding="utf-8")
    print("built", ", ".join(str(p.relative_to(ROOT)) for p in sorted(ROOT.rglob("index.html"))))


if __name__ == "__main__":
    main()
