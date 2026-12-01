1. Valisime monoliidi, sest töö kallal tegeleb ainult 2 inimest. Pluss monoliidi on lihtsam käivitada ja rakendada. Monoliitne Django rakendust on lihtsam siluda, testida ja õppida.

2. Brauser → WSGI/Django → Middleware → URL Resolver (urls.py) → View (views.py) → Andmebaas (toores SQL) → Template / HttpResponse → Middleware → Brauser

3. Brauser → WSGI/Django → Middleware → URL Resolver (urls.py) → View (views.py) → Django ORM (models.py) → Andmebaas → Template / HttpResponse → Middleware → Brauser