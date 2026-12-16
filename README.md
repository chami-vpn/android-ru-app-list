<p align="center"><img src="assets/banner.svg" width="100%" alt="Android RU App List"></p>

<p align="center">Имена пакетов российских Android-приложений и отпечатки SHA-256<br>их сертификатов подписи для маршрутизации и фильтрации трафика.</p>

<p align="center"><a href="https://github.com/chami-vpn/android-ru-app-list/releases/latest"><img src="assets/download.svg" width="202" alt="Скачать каталог"></a></p>

<!-- snapshot -->
<p align="center"><a href="https://github.com/chami-vpn/android-ru-app-list/releases/tag/v1.0.0"><kbd>v1.0.0</kbd></a> <a href="https://github.com/chami-vpn/android-ru-app-list/releases/download/v1.0.0/2026121303.tsv"><kbd>TSV</kbd></a> <a href="https://github.com/chami-vpn/android-ru-app-list/releases/download/v1.0.0/manifest.json"><kbd>manifest.json</kbd></a> <a href="LICENSE"><kbd>CC0 1.0</kbd></a><br><b>728</b> пакетов · <b>750</b> пар «пакет — отпечаток»</p>
<!-- /snapshot -->

<p align="center"><a href="README.en.md">English</a> · <a href="VERIFY.md">Проверка</a> · <a href="https://github.com/chami-vpn/android-ru-app-list/releases">Все выпуски</a></p>

## Как использовать

1. В разделе **Assets** одного выпуска скачайте файл с расширением `.tsv` и `manifest.json`. В архивах **Source code** этих файлов нет.
2. [Проверьте подпись и контрольную сумму](VERIFY.md). Найдите точное имя пакета с учётом регистра.
3. Вычислите SHA-256 от байтов сертификата подписи в формате DER. Сравните результат с каждым отпечатком этой строки. Если совпадения нет, считайте приложение неподтверждённым.

## Формат TSV

UTF-8 без заголовка. В каждой строке имя пакета отделено табуляцией от отпечатков. Отпечаток состоит из 64 строчных шестнадцатеричных символов без двоеточий. Несколько отпечатков разделены пробелами.

```text
aero.pobeda.twa	ed46409ab4b1edc1bda94283ea464a6057181e6bb73fdcee55a7ede4df6bd027
```

Разные пакеты могут иметь один сертификат, а у разных магазинов могут быть свои подписи одного приложения. Каталог не охватывает все варианты распространения и не гарантирует безопасность приложения.

## Условия использования

Данные TSV и метаданные снимков доступны на условиях [CC0 1.0](LICENSE) в пределах прав составителя. Их можно копировать, изменять и использовать в коммерческих продуктах. Ссылку на [источник](https://github.com/chami-vpn/android-ru-app-list) можно оставить по желанию.

CC0 относится только к данным каталога. Она не распространяется на код, приложения или товарные знаки.
