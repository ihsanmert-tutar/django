# TaskFlow API - Görev Yönetim Sistemi

Bu proje, Django REST Framework kullanılarak geliştirilmiş, rol tabanlı bir görev yönetim sistemidir. Modern bir HTML/JS arayüzü ile kullanıcı yönetimi ve görev takibi sağlar.

## Özellikler

-   **JWT Kimlik Doğrulama**: Güvenli giriş ve çıkış işlemleri.
-   **Rol Tabanlı Yetkilendirme**:
    -   **Admin**: Tüm kullanıcıları görebilir, rollerini değiştirebilir ve görev atayabilir.
    -   **Manager**: Diğer çalışanları (Employee) görebilir ve onlara görev atayabilir.
    -   **Employee**: Sadece kendisine atanan görevleri görebilir ve durumlarını (To Do, In Progress, Done) güncelleyebilir.
-   **Modern Arayüz**: Glassmorphism tasarımı, sade ve kullanıcı dostu SPA arayüzü.
-   **API Dökümantasyonu**: Swagger UI ile otomatik API dokümantasyonu (`/api/docs/`).

## Kurulum

1.  Proje dizinine gidin:
    ```bash
    cd taskflow-api
    ```
2.  Sanal ortam oluşturun ve aktifleştirin:
    ```bash
    python -m venv .venv
    .venv\Scripts\activate  # Windows
    source .venv/bin/activate # macOS/Linux
    ```
3.  Bağımlılıkları yükleyin:
    ```bash
    pip install django djangorestframework djangorestframework-simplejwt django-filter drf-spectacular django-cors-headers python-dotenv
    ```
4.  Veritabanını hazırlayın:
    ```bash
    python manage.py migrate
    ```
5.  Sunucuyu başlatın:
    ```bash
    python manage.py runserver
    ```

Arayüze `http://127.0.0.1:8000/` adresinden ulaşabilirsiniz.

## Kullanım Notları

-   Kayıt ekranından istediğiniz rolü seçerek yeni kullanıcılar oluşturabilirsiniz.
-   Görev ataması yapmak için kullanıcı IDsini sağ taraftaki panelden öğrenebilirsiniz.
-   Dosyalar:
    -   `templates/index.html`: Ana arayüz dosyası.
    -   `users/`: Kullanıcı ve rol yönetimi.
    -   `tasks/`: Görev yönetimi ve izinler.
