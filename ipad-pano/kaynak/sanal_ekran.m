// iPad için Mac'e sanal ikinci ekran ekler (macOS CGVirtualDisplay, ücretsiz, ek program gerekmez).
// Süreç çalıştığı sürece ekran vardır; kapanınca ekran kaybolur.
// Derleme: clang -fobjc-arc -framework Foundation -framework CoreGraphics sanal_ekran.m -o sanal_ekran
// Kullanım: ./sanal_ekran [genislik yukseklik]   (varsayılan 1024 768, HiDPI = 2048x1536 piksel)
#import <Foundation/Foundation.h>
#import <CoreGraphics/CoreGraphics.h>

@interface CGVirtualDisplayDescriptor : NSObject
@property(retain) dispatch_queue_t queue;
@property(copy) NSString *name;
@property unsigned int maxPixelsWide, maxPixelsHigh;
@property CGSize sizeInMillimeters;
@property unsigned int productID, vendorID, serialNum;
@property(copy) void (^terminationHandler)(id, id);
@end

@interface CGVirtualDisplayMode : NSObject
- (instancetype)initWithWidth:(unsigned int)w height:(unsigned int)h refreshRate:(double)r;
@end

@interface CGVirtualDisplaySettings : NSObject
@property(retain) NSArray *modes;
@property unsigned int hiDPI;
@end

@interface CGVirtualDisplay : NSObject
- (instancetype)initWithDescriptor:(CGVirtualDisplayDescriptor *)d;
- (BOOL)applySettings:(CGVirtualDisplaySettings *)s;
@property(readonly) CGDirectDisplayID displayID;
@end

int main(int argc, const char *argv[]) {
    @autoreleasepool {
        unsigned int w = argc > 2 ? atoi(argv[1]) : 1024;
        unsigned int h = argc > 2 ? atoi(argv[2]) : 768;

        CGVirtualDisplayDescriptor *d = [CGVirtualDisplayDescriptor new];
        d.queue = dispatch_get_main_queue();
        d.name = @"iPad";
        d.maxPixelsWide = w * 2;
        d.maxPixelsHigh = h * 2;
        d.sizeInMillimeters = CGSizeMake(197, 148);  // 9,7" iPad ekranı
        d.productID = 0x1234;
        d.vendorID = 0x3456;
        d.serialNum = 0x0001;
        d.terminationHandler = ^(id a, id b) { exit(1); };

        CGVirtualDisplay *ekran = [[CGVirtualDisplay alloc] initWithDescriptor:d];
        if (!ekran) { fprintf(stderr, "sanal ekran oluşturulamadı\n"); return 1; }

        CGVirtualDisplaySettings *s = [CGVirtualDisplaySettings new];
        s.hiDPI = 1;
        s.modes = @[[[CGVirtualDisplayMode alloc] initWithWidth:w height:h refreshRate:60]];
        if (![ekran applySettings:s]) { fprintf(stderr, "ayar uygulanamadı\n"); return 1; }

        // macOS yeni ekranı bazen ana ekranı aynalayan ana ekran yapar: aynalamayı kapat,
        // gerçek monitörü ana ekran bırak, sanal ekranı onun sağına koy.
        CGDirectDisplayID sanal = ekran.displayID;
        for (int deneme = 0; deneme < 10; deneme++) {
            [NSThread sleepForTimeInterval:1.0];
            CGDirectDisplayID liste[16]; uint32_t n = 0;
            CGGetOnlineDisplayList(16, liste, &n);
            CGDirectDisplayID gercek = 0;
            for (uint32_t i = 0; i < n; i++) if (liste[i] != sanal) { gercek = liste[i]; break; }
            if (!gercek) continue;
            CGDisplayConfigRef c;
            CGBeginDisplayConfiguration(&c);
            for (uint32_t i = 0; i < n; i++) CGConfigureDisplayMirrorOfDisplay(c, liste[i], kCGNullDirectDisplay);
            CGConfigureDisplayOrigin(c, gercek, 0, 0);
            CGConfigureDisplayOrigin(c, sanal, (int32_t)CGDisplayPixelsWide(gercek), 0);
            CGCompleteDisplayConfiguration(c, kCGConfigurePermanently);
            [NSThread sleepForTimeInterval:1.0];
            if (!CGDisplayIsInMirrorSet(sanal) && CGDisplayIsMain(gercek)) break;
        }

        printf("Sanal ekran hazır: iPad %ux%u (HiDPI), displayID %u\n", w, h, ekran.displayID);
        fflush(stdout);
        dispatch_main();
    }
}
