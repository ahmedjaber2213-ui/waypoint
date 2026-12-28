import pathlib, shutil, json
T = r'''Add tunnel to WireGuard…|إضافة النفق إلى WireGuard…
Away from Wi-Fi|بعيداً عن الواي فاي
Back to your real location.|عدت إلى موقعك الحقيقي.
Backend error \(code): \(message)|خطأ \(code): \(message)
Cancel|إلغاء
Connect when the iPhone joins Wi-Fi|اتصل عند دخول الواي فاي
Connected. Checking / mounting DDI (can take a minute)…|تم الاتصال، جارٍ فحص DDI (قد يأخذ دقيقة)…
Connecting to \(AppFiles.host)…|جارٍ الاتصال بـ \(AppFiles.host)…
Connection lost and couldn't reconnect: \(reason)|انقطع الاتصال وتعذرت إعادته: \(reason)
Connection lost: \(reason). Reconnecting needs Wi-Fi.|انقطع الاتصال: \(reason). إعادة الاتصال تحتاج واي فاي.
Copy coordinates|نسخ الإحداثيات
Couldn't load route|تعذر تحميل المسار
Coordinates out of range.|الإحداثيات خارج النطاق.
DDI already mounted.\n|DDI مثبتة مسبقاً.\n
DDI mounted just now.\n|تم تثبيت DDI الآن.\n
Developer Disk Image bundled|صورة المطور مضمنة
Device address|عنوان الجهاز
Diagnostics|التشخيص
Disconnect|قطع الاتصال
Done|تم
Drive|سيارة
Walk|مشي
Cycle|دراجة
Speed|السرعة
Run|تشغيل
Edit saved places|تعديل الأماكن المحفوظة
Errors: \(st.errors)|الأخطاء: \(st.errors)
Get WireGuard on the App Store|تحميل WireGuard من المتجر
Go|اذهب
Go to coordinates|الذهاب إلى الإحداثيات
Handshakes answered: \(st.handshakes)|المصافحات: \(st.handshakes)
Import GPX Route…|استيراد مسار GPX…
Import pairing file…|استيراد ملف الاقتران…
Replace pairing file…|استبدال ملف الاقتران…
Latitude|خط العرض
Longitude|خط الطول
Log|السجل
Menu|القائمة
Move here|انتقل هنا
Name|الاسم
Place|المكان
No Developer Disk Image in this build|لا توجد صورة مطور في هذه النسخة
No pairing file yet. Import one in Setup.|لا يوجد ملف اقتران. استورده من الإعداد.
No pairing file|لا يوجد ملف اقتران
Pairing file imported|تم استيراد ملف الاقتران
RemotePairing identity imported (iOS 27 route)|تم استيراد ملف الاقتران
No route|لا يوجد مسار
No saved places. Drop a pin and tap the star to save it.|لا توجد أماكن محفوظة. ضع دبوساً واضغط النجمة.
Not connected to device services.|غير متصل بخدمات الجهاز.
Packets reflected: \(st.reflected)|الحزم المعادة: \(st.reflected)
Real location · still connected|الموقع الحقيقي · ما زال متصلاً
Real location|الموقع الحقيقي
Reconnecting (try \(attempt))…|إعادة الاتصال (محاولة \(attempt))…
Remind me before it expires|ذكرني قبل انتهاء التوقيع
Remove pin|إزالة الدبوس
Remove route|إزالة المسار
Restoring real location…|جارٍ استعادة الموقع الحقيقي…
Save place|حفظ المكان
Save|حفظ
Saved Places|الأماكن المحفوظة
Search a place or paste lat, lon|ابحث عن مكان أو الصق الإحداثيات
Setting location…|جارٍ تعيين الموقع…
Setup|الإعداد
Shortcut name|اسم الاختصار
Signing|التوقيع
Simulating \(c.formatted)|الموقع المحاكى \(c.formatted)
Start|ابدأ
Stop|إيقاف
Stay connected after Stop|البقاء متصلاً بعد الإيقاف
Switch VPN to WireGuard on Start|التبديل إلى WireGuard عند البدء
Tap the map or search to drop a pin.|اضغط على الخريطة أو ابحث لوضع دبوس.
Test connection and mount DDI|اختبار الاتصال وتثبيت DDI
Use loopback (\(DeviceEndpoint.loopbackHost))|استخدم (\(DeviceEndpoint.loopbackHost))
VPN switching|تبديل VPN
WireGuard → Waypoint datagrams: \(st.datagrams)|حزم WireGuard: \(st.datagrams)
1. Pairing file|١. ملف الاقتران
2. Loopback VPN|٢. نفق VPN
3. Check|٣. الفحص'''
pairs=[l.split('|',1) for l in T.splitlines()]
hit=set()
for f in pathlib.Path('app/Waypoint').rglob('*.swift'):
    if 'Intents' in f.parts: continue
    s=f.read_text()
    for e,a in pairs:
        if f'"{e}"' in s: s=s.replace(f'"{e}"',f'"{a}"'); hit.add(e)
    f.write_text(s)
print(len(hit),'of',len(pairs),'missed:',[e for e,a in pairs if e not in hit])
y=pathlib.Path('app/project.yml'); s=y.read_text()
s=s.replace('CFBundleDisplayName: Waypoint','CFBundleDisplayName: A7M\n        CFBundleDevelopmentRegion: ar\n        CFBundleLocalizations: [ar]')
s=s.replace('SWIFT_VERSION: "5.0"','SWIFT_VERSION: "5.0"\n        ASSETCATALOG_COMPILER_APPICON_NAME: AppIcon')
y.write_text(s)
d=pathlib.Path('app/Waypoint/Assets.xcassets/AppIcon.appiconset'); d.mkdir(parents=True,exist_ok=True)
shutil.copy('A7M-icon.png',d/'icon.png')
(d/'Contents.json').write_text(json.dumps({"images":[{"filename":"icon.png","idiom":"universal","platform":"ios","size":"1024x1024"}],"info":{"author":"xcode","version":1}}))

# ---- favorites folders + nicer main screen ----
def patch(path, old, new):
    p=pathlib.Path(path); s=p.read_text()
    assert old in s, f'{path}: missing {old!r}'
    p.write_text(s.replace(old,new,1))
S='app/Waypoint/Places/SavedPlaces.swift'
patch(S,'    var longitude: Double\n','    var longitude: Double\n    var category: String? = nil\n\n    var folder: PlaceFolder { PlaceFolder(rawValue: category ?? "") ?? .other }\n')
patch(S,'    func rename(','    func setFolder(_ id: SavedPlace.ID, _ folder: PlaceFolder) {\n        guard let i = places.firstIndex(where: { $0.id == id }) else { return }\n        places[i].category = folder.rawValue\n        save()\n    }\n\n    func rename(')
patch(S,'struct SavedPlace:','''enum PlaceFolder: String, CaseIterable, Identifiable {
    case home, work, travel, food, other
    var id: String { rawValue }
    var title: String {
        switch self {
        case .home: "البيت"
        case .work: "العمل"
        case .travel: "السفر"
        case .food: "المطاعم والمقاهي"
        case .other: "أخرى"
        }
    }
    var icon: String {
        switch self {
        case .home: "house.fill"
        case .work: "briefcase.fill"
        case .travel: "airplane"
        case .food: "cup.and.saucer.fill"
        case .other: "star.fill"
        }
    }
    var color: Color {
        switch self {
        case .home: .teal
        case .work: .indigo
        case .travel: .orange
        case .food: .pink
        case .other: .yellow
        }
    }
}

struct SavedPlace:''')
patch(S,'import Foundation','import Foundation\nimport SwiftUI')
pathlib.Path('app/Waypoint/Places/PlacesView.swift').write_text('''import SwiftUI

struct PlacesView: View {
    @Environment(AppModel.self) private var model
    @Environment(\\.dismiss) private var dismiss
    @State private var query = ""
    @State private var renaming: SavedPlace?
    @State private var newName = ""

    private func items(_ folder: PlaceFolder) -> [SavedPlace] {
        model.places.places.filter { $0.folder == folder && (query.isEmpty || $0.name.localizedCaseInsensitiveContains(query)) }
    }

    var body: some View {
        NavigationStack {
            List {
                if model.places.places.isEmpty {
                    ContentUnavailableView("لا توجد أماكن محفوظة", systemImage: "folder",
                                           description: Text("ضع دبوساً على الخريطة واضغط النجمة."))
                }
                ForEach(PlaceFolder.allCases) { folder in
                    let list = items(folder)
                    if !list.isEmpty {
                        Section {
                            ForEach(list) { row($0) }
                        } header: {
                            Label("\\(folder.title) (\\(list.count))", systemImage: folder.icon)
                                .foregroundStyle(folder.color)
                        }
                    }
                }
            }
            .searchable(text: $query, prompt: "ابحث بالاسم")
            .navigationTitle("المحفوظات")
            .toolbar {
                ToolbarItem(placement: .confirmationAction) { Button("تم") { dismiss() } }
            }
            .alert("تعديل الاسم", isPresented: Binding(get: { renaming != nil }, set: { if !$0 { renaming = nil } })) {
                TextField("الاسم", text: $newName)
                Button("حفظ") { if let p = renaming, !newName.isEmpty { model.places.rename(p.id, to: newName) } }
                Button("إلغاء", role: .cancel) {}
            }
        }
    }

    private func row(_ p: SavedPlace) -> some View {
        Button {
            model.dropPin(at: p.coordinate, title: p.name, recenter: true)
            dismiss()
        } label: {
            HStack(spacing: 12) {
                Image(systemName: p.folder.icon)
                    .foregroundStyle(.white)
                    .frame(width: 34, height: 34)
                    .background(p.folder.color.gradient, in: RoundedRectangle(cornerRadius: 9))
                VStack(alignment: .leading) {
                    Text(p.name).foregroundStyle(.primary)
                    Text(p.coordinate.formatted).font(.caption.monospaced()).foregroundStyle(.secondary)
                }
            }
        }
        .contextMenu {
            Menu("نقل إلى مجلد", systemImage: "folder") {
                ForEach(PlaceFolder.allCases) { f in
                    Button(f.title, systemImage: f.icon) { model.places.setFolder(p.id, f) }
                }
            }
            Button("تعديل الاسم", systemImage: "pencil") { newName = p.name; renaming = p }
        }
        .swipeActions {
            Button("حذف", role: .destructive) {
                if let i = model.places.places.firstIndex(where: { $0.id == p.id }) {
                    model.places.remove(at: IndexSet(integer: i))
                }
            }
        }
    }
}
''')
Q='app/Waypoint/Places/QuickPlacesBar.swift'
patch(Q,'active ? "location.fill" : "star.fill"','active ? "location.fill" : place.folder.icon')
C='app/Waypoint/Map/ContentView.swift'
patch(C,'    @State private var showPlaces = false\n','    @State private var showPlaces = false\n    @AppStorage("satellite") private var satellite = false\n')
patch(C,'            .mapControls {','            .mapStyle(satellite ? .hybrid : .standard)\n            .mapControls {')
patch(C,'                Menu {\n','''                VStack(spacing: 8) {
                Button { showPlaces = true } label: {
                    Image(systemName: "folder.fill").frame(width: 20, height: 20)
                        .padding(12).background(.regularMaterial, in: Circle())
                }
                Button { satellite.toggle() } label: {
                    Image(systemName: satellite ? "map.fill" : "globe.asia.australia.fill").frame(width: 20, height: 20)
                        .padding(12).background(.regularMaterial, in: Circle())
                }
                Menu {
''')
patch(C,'.accessibilityLabel(','.accessibilityLabel(')
p=pathlib.Path(C); s=p.read_text()
i=s.index('.accessibilityLabel('); j=s.index('\n',i)
p.write_text(s[:j]+'\n                }'+s[j:])
patch(C,'        .onAppear { model.onLaunch() }','        .tint(.teal)\n        .onAppear { model.onLaunch() }')
print('ui ok')
