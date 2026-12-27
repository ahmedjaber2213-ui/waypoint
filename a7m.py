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
