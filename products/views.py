from rest_framework import generics, filters, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductListView(generics.ListAPIView):
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'brand', 'description', 'category__name']
    ordering_fields = ['price', 'rating', 'created_at']

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True).select_related('category')
        category_slug = self.request.query_params.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        return queryset


class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.filter(is_active=True).select_related('category')
    serializer_class = ProductSerializer
    lookup_field = 'slug'


class SeedCatalogView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        categories_data = [
            ("Mobiles & Tablets", "mobiles"),
            ("Electronics & Laptops", "electronics"),
            ("Gaming & Audio", "gaming"),
            ("Fashion & Footwear", "fashion"),
            ("Watches & Bags", "accessories"),
            ("Home & Kitchen", "home-kitchen"),
        ]
        cats = {}
        for name, slug in categories_data:
            obj, _ = Category.objects.get_or_create(slug=slug, defaults={"name": name})
            if obj.name != name:
                obj.name = name
                obj.save()
            cats[slug] = obj

        sample_products = [
            # ==================== 1. MOBILES & TABLETS (6 Products) ====================
            ("OnePlus Nord CE 4 5G (8GB RAM, 256GB)", "oneplus-nord-ce-4", "OnePlus", "100W SUPERVOOC Fast Charging, Snapdragon 7 Gen 3, 120Hz Fluid AMOLED Display, Sony LYT-600 OIS Camera.", 27999, 24999, 4.6, 3420, 18, "https://images.unsplash.com/photo-1598327105666-5b89351aff97?auto=format&fit=crop&w=700&q=80", "mobiles"),
            ("Apple iPhone 15 (128GB, Blue)", "apple-iphone-15-blue", "Apple", "Dynamic Island, 48MP Main Camera with 2x Telephoto, A16 Bionic Chip, USB-C, Ceramic Shield Front.", 79900, 65999, 4.8, 9410, 14, "https://images.unsplash.com/photo-1695048133142-1a20484d2569?auto=format&fit=crop&w=700&q=80", "mobiles"),
            ("Samsung Galaxy S24 Ultra 5G (Titanium Gray, 256GB)", "samsung-s24-ultra", "Samsung", "Built-in S Pen, 200MP ProVisual AI Camera, Snapdragon 8 Gen 3 for Galaxy, Titanium Armor Frame.", 134999, 119999, 4.9, 5120, 9, "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?auto=format&fit=crop&w=700&q=80", "mobiles"),
            ("Google Pixel 8a 5G (Obsidian, 128GB)", "google-pixel-8a", "Google", "Google Tensor G3 Chip, Best Take & Magic Editor AI Camera, 7 Years of OS & Security Updates, 120Hz Actua Display.", 52999, 42999, 4.6, 1980, 16, "https://images.unsplash.com/photo-1592899677977-9c10ca588bbd?auto=format&fit=crop&w=700&q=80", "mobiles"),
            ("Samsung Galaxy Tab S9 FE (10.9-inch, Wi-Fi)", "galaxy-tab-s9-fe", "Samsung", "IP68 Water & Dust Resistant, S Pen Included in Box, 90Hz WUXGA+ Display, 8000mAh All-Day Battery.", 44999, 34999, 4.5, 1870, 11, "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?auto=format&fit=crop&w=700&q=80", "mobiles"),
            ("Apple iPad Air M2 (11-inch, Space Gray, 128GB)", "apple-ipad-air-m2", "Apple", "Blazing-fast Apple M2 chip, Liquid Retina Display, Landscape 12MP Ultra Wide Front Camera, Touch ID.", 59900, 54900, 4.8, 2740, 13, "https://images.unsplash.com/photo-1561154464-82e9adf32764?auto=format&fit=crop&w=700&q=80", "mobiles"),

            # ==================== 2. ELECTRONICS & LAPTOPS (6 Products) ====================
            ("Apple MacBook Air M2 (13.6-inch, Midnight)", "macbook-air-m2", "Apple", "Liquid Retina Display, 8GB Unified Memory, 256GB SSD Storage, Backlit Magic Keyboard, 18-Hour Battery.", 114900, 92990, 4.9, 1890, 9, "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=700&q=80", "electronics"),
            ("ASUS ROG Strix G16 Gaming Laptop (RTX 4060)", "asus-rog-strix-g16", "ASUS", "13th Gen Intel Core i7-13650HX, 16GB DDR5, 1TB PCIe 4.0 SSD, 165Hz FHD+ Anti-Glare ROG Nebula Display.", 144990, 119990, 4.7, 1120, 7, "https://images.unsplash.com/photo-1603302576837-37561b2e2302?auto=format&fit=crop&w=700&q=80", "electronics"),
            ("Dell XPS 13 OLED Evo Laptop (16GB, 512GB)", "dell-xps-13-oled", "Dell", "Intel Core Ultra 7, 13.4-inch 3K InfinityEdge OLED Touch Display, CNC Machined Aluminum Chassis, 1.17kg.", 159990, 134990, 4.7, 840, 8, "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?auto=format&fit=crop&w=700&q=80", "electronics"),
            ("Dell UltraSharp 27-inch 4K USB-C Hub Monitor", "dell-ultrasharp-27-4k", "Dell", "IPS Black Technology, 98% DCI-P3 Color Accuracy, 90W USB-C Power Delivery, Height-Adjustable Ergonomic Stand.", 58999, 44499, 4.7, 760, 13, "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?auto=format&fit=crop&w=700&q=80", "electronics"),
            ("Sony Alpha ILCE-6400M Mirrorless Camera Kit", "sony-alpha-a6400", "Sony", "24.2MP Exmor CMOS Sensor, Real-Time Eye Autofocus, 4K HDR Video Recording, 18-135mm Zoom Lens Included.", 116990, 96490, 4.8, 1490, 6, "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?auto=format&fit=crop&w=700&q=80", "electronics"),
            ("Samsung T7 Shield 2TB Rugged Portable SSD", "samsung-t7-shield-2tb", "Samsung", "Up to 1,050MB/s Transfer Speeds, IP65 Water & Dust Resistance, USB 3.2 Gen 2 Type-C, Drop Resistant up to 3m.", 24999, 15499, 4.8, 3910, 24, "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?auto=format&fit=crop&w=700&q=80", "electronics"),

            # ==================== 3. GAMING & AUDIO (6 Products) ====================
            ("Sony WH-1000XM5 Wireless ANC Headphones", "sony-wh-1000xm5", "Sony", "Industry-Leading Active Noise Cancellation, 30 Hours Battery Life, Multipoint Connection, Crystal Clear Calling.", 34990, 26990, 4.8, 4120, 14, "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=700&q=80", "gaming"),
            ("Sony PlayStation 5 Slim Console (1TB Disc Edition)", "sony-ps5-slim", "PlayStation", "Ultra-High Speed 1TB SSD, Ray Tracing, 4K-TV Gaming up to 120fps, Haptic Feedback DualSense Controller.", 54990, 49990, 4.9, 6320, 10, "https://images.unsplash.com/photo-1606813907291-d86efa9b94db?auto=format&fit=crop&w=700&q=80", "gaming"),
            ("Keychron K2 Pro Wireless Mechanical Keyboard", "keychron-k2-pro", "Keychron", "QMK/VIA Programmable, Hot-Swappable Tactile Brown Switches, RGB Backlight, Mac & Windows Layout.", 11999, 8999, 4.7, 940, 21, "https://images.unsplash.com/photo-1587829741301-dc798b83add3?auto=format&fit=crop&w=700&q=80", "gaming"),
            ("Logitech G Pro X Superlight Wireless Gaming Mouse", "logitech-g-pro-x", "Logitech G", "Ultra-Lightweight under 63g, HERO 25K Sensor, Zero-Additive PTFE Feet, 70-Hour Battery Life.", 15995, 10995, 4.8, 2810, 17, "https://images.unsplash.com/photo-1527814050087-3793815479db?auto=format&fit=crop&w=700&q=80", "gaming"),
            ("JBL Flip 6 Waterproof Portable Bluetooth Speaker", "jbl-flip-6-speaker", "JBL", "Bold JBL Original Pro Sound with Racetrack Woofer, IP67 Waterproof & Dustproof, 12 Hours Playtime, PartyBoost.", 13999, 9499, 4.6, 7420, 25, "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?auto=format&fit=crop&w=700&q=80", "gaming"),
            ("Apple AirPods Pro (2nd Generation, USB-C)", "apple-airpods-pro-2", "Apple", "2x Active Noise Cancellation, Adaptive Transparency, Personalized Spatial Audio, MagSafe Charging Case.", 24900, 21499, 4.8, 8640, 19, "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?auto=format&fit=crop&w=700&q=80", "gaming"),

            # ==================== 4. FASHION & FOOTWEAR (6 Products) ====================
            ("Nike Air Zoom Pegasus 40 Running Shoes", "nike-pegasus-40", "Nike", "Responsive React foam with dual Zoom Air units for daily road running, breathable engineered mesh upper.", 11895, 7995, 4.7, 2150, 28, "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=700&q=80", "fashion"),
            ("Adidas Ultraboost Light Running Sneakers", "adidas-ultraboost-light", "Adidas", "30% Lighter BOOST Midsole for epic energy return, PRIMEKNIT+ forged upper, Continental Rubber outsole.", 18999, 12499, 4.7, 1690, 20, "https://images.unsplash.com/photo-1608231387042-66d1773070a5?auto=format&fit=crop&w=700&q=80", "fashion"),
            ("Levi's Men Slim Fit Mid-Rise Stretch Jeans", "levis-slim-jeans", "Levi's", "Classic 5-pocket styling crafted with soft stretch denim for all-day comfort and clean modern taper.", 4199, 2399, 4.4, 5430, 40, "https://images.unsplash.com/photo-1542272604-787c3835535d?auto=format&fit=crop&w=700&q=80", "fashion"),
            ("Ray-Ban Aviator Classic Polarized Sunglasses", "rayban-aviator-classic", "Ray-Ban", "Iconic pilot metal frame with G-15 polarized crystal lenses, 100% UV protection and leather carrying case.", 10590, 7890, 4.6, 1520, 19, "https://images.unsplash.com/photo-1511499767150-a48a237f0083?auto=format&fit=crop&w=700&q=80", "fashion"),
            ("Tommy Hilfiger Men Classic Leather Biker Jacket", "tommy-leather-jacket", "Tommy Hilfiger", "Supple faux-leather shell, quilted inner lining, metallic zip pockets, tailored modern regular fit.", 12999, 8499, 4.5, 620, 14, "https://images.unsplash.com/photo-1551028719-00167b16eac5?auto=format&fit=crop&w=700&q=80", "fashion"),
            ("Allen Solly Men Slim Fit Oxford Cotton Shirt", "allen-solly-oxford-shirt", "Allen Solly", "100% Breathable Pima Cotton Oxford weave, button-down collar, crisp office-to-evening silhouette.", 2799, 1599, 4.4, 4180, 35, "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?auto=format&fit=crop&w=700&q=80", "fashion"),

            # ==================== 5. WATCHES & BAGS (6 Products) ====================
            ("Samsung Galaxy Watch 6 Classic LTE (47mm)", "galaxy-watch-6-classic", "Samsung", "Rotating Bezel, Sapphire Crystal Glass, Advanced Sleep Coaching, BioActive Heart & Body Composition Sensor.", 36999, 21999, 4.5, 980, 22, "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=700&q=80", "accessories"),
            ("Apple Watch Series 9 GPS (45mm, Midnight Aluminum)", "apple-watch-series-9", "Apple", "S9 SiP with Double Tap Gesture, Always-On Retina Display up to 2000 nits, ECG & Blood Oxygen Apps.", 44900, 38900, 4.8, 3290, 15, "https://images.unsplash.com/photo-1546868871-7041f2a55e12?auto=format&fit=crop&w=700&q=80", "accessories"),
            ("Fossil Grant Chronograph Genuine Leather Watch", "fossil-grant-chronograph", "Fossil", "44mm Stainless Steel Case, Roman Numeral Dial, Quartz Chronograph Movement, Interchangeable Brown Leather Strap.", 12495, 8745, 4.6, 2890, 18, "https://images.unsplash.com/photo-1524592094714-0f0654e20314?auto=format&fit=crop&w=700&q=80", "accessories"),
            ("Mokobara Overnighter Laptop Backpack (30L)", "mokobara-backpack", "Mokobara", "Water-resistant vegan leather & nylon shell, 16-inch padded laptop compartment, luggage sleeve & magnetic snap.", 7999, 4999, 4.8, 1640, 19, "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=700&q=80", "accessories"),
            ("Samsonite Octolite Neo Cabin Hard Trolley (55cm)", "samsonite-cabin-trolley", "Samsonite", "Ultra-lightweight Polypropylene shell, 360-degree dual spinner wheels, built-in TSA lock, expandable capacity.", 16500, 11200, 4.7, 1130, 12, "https://images.unsplash.com/photo-1565026057447-bc90a3dceb87?auto=format&fit=crop&w=700&q=80", "accessories"),
            ("Urban Forest Oliver RFID Genuine Leather Wallet", "urban-forest-wallet", "Urban Forest", "Handcrafted full-grain leather bi-fold wallet with RFID blocking shield, 8 card slots & gift box.", 1999, 799, 4.4, 9240, 50, "https://images.unsplash.com/photo-1627123424574-724758594e93?auto=format&fit=crop&w=700&q=80", "accessories"),

            # ==================== 6. HOME & KITCHEN (6 Products) ====================
            ("Philips Air Fryer HD9252/90 (4.1L Digital)", "philips-air-fryer", "Philips", "Rapid Air Technology with up to 90% less fat, Touch Screen with 7 presets, Dishwasher-safe QuickClean basket.", 11995, 7499, 4.6, 8920, 12, "https://images.unsplash.com/photo-1585515320310-259814833e62?auto=format&fit=crop&w=700&q=80", "home-kitchen"),
            ("De'Longhi Dedica Espresso & Cappuccino Maker", "delonghi-espresso-maker", "De'Longhi", "15-Bar Professional Pressure, Adjustable Milk Frother, Slim 6-inch Stainless Steel Body, Thermoblock Heating.", 29990, 21990, 4.7, 1340, 8, "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?auto=format&fit=crop&w=700&q=80", "home-kitchen"),
            ("Dyson V8 Absolute Cordless Vacuum Cleaner", "dyson-v8-vacuum", "Dyson", "115 AW Powerful Suction, De-tangling Motorbar Cleaner Head, Whole-Machine Filtration, Up to 40 Mins Runtime.", 43900, 32900, 4.8, 2410, 9, "https://images.unsplash.com/photo-1558317374-067fb5f30001?auto=format&fit=crop&w=700&q=80", "home-kitchen"),
            ("Bosch 750W TrueMixx Pro Mixer Grinder (4 Jars)", "bosch-truemixx-750w", "Bosch", "750W High-Torque Motor, Stone Pounding Technology for authentic dry grinding, MaxxJuice Extractor jar included.", 9990, 6299, 4.5, 4760, 16, "https://images.unsplash.com/photo-1570222094114-d054a817e56b?auto=format&fit=crop&w=700&q=80", "home-kitchen"),
            ("Philips Smart Wi-Fi LED Ambient Floor Lamp", "philips-smart-floor-lamp", "Philips", "16 Million Colors, Voice Control with Alexa & Google Assistant, Music Sync Mode, Minimalist Corner Design.", 8999, 5499, 4.5, 1890, 22, "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?auto=format&fit=crop&w=700&q=80", "home-kitchen"),
            ("Prestige Svachh Tri-Ply Stainless Steel Cookware Set", "prestige-triply-cookware", "Prestige", "3-Piece Induction & Gas Compatible Kadai, Fry Pan & Tope with Glass Lids, Even Heat Distribution.", 6495, 3899, 4.4, 3150, 27, "https://images.unsplash.com/photo-1584990347449-fd98bc063110?auto=format&fit=crop&w=700&q=80", "home-kitchen"),
        ]

        created_count = 0
        for name, slug, brand, desc, mrp, price, rating, reviews, stock, img, cat_slug in sample_products:
            _, created = Product.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "brand": brand,
                    "description": desc,
                    "mrp": mrp,
                    "price": price,
                    "rating": rating,
                    "reviews_count": reviews,
                    "stock": stock,
                    "image": img,
                    "category": cats[cat_slug],
                    "is_active": True,
                },
            )
            if created:
                created_count += 1

        return Response({"message": f"All 36 Products Loaded (6 per Category)! ({created_count} new items added)"})