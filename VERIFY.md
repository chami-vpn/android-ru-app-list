# Проверка выпуска

[English](#verify-a-release) · [Каталог](README.md)

Сохраните [verify.py](verify.py) и [catalog-public.pem](catalog-public.pem) рядом из доверенной копии репозитория. Скачайте TSV и `manifest.json` из [одного выпуска](https://github.com/chami-vpn/android-ru-app-list/releases/latest) в папку `snapshot`. Нужны Python 3.9+ и OpenSSL.

```sh
python3 verify.py snapshot
```

Скрипт проверяет подпись ECDSA P-256 с SHA-256 по исходным байтам `payload` до разбора JSON. Затем сверяет размер и SHA-256 файла, формат строк, уникальность и число пакетов. При ошибке код возврата ненулевой. Такой файл использовать нельзя.

Для защиты от отката добавьте `--min-version` с номером последнего принятого снимка. Номер снимка задаёт имя TSV. Например, для выпуска `v1.0.0` это `2026121303`. Старые подписи остаются действительными.

При первом использовании сверьте отпечаток ключа ниже с доверенной копией. Сохраните проверенный ключ отдельно.

## Verify a release

[Catalog](README.en.md)

Keep [verify.py](verify.py) and [catalog-public.pem](catalog-public.pem) together from a trusted checkout. Download the TSV and `manifest.json` from the [same release](https://github.com/chami-vpn/android-ru-app-list/releases/latest) into a directory named `snapshot`. With Python 3.9+ and OpenSSL installed, run the following command.

```sh
python3 verify.py snapshot
```

The script verifies the DER-encoded ECDSA P-256 signature over the original Base64-decoded payload using SHA-256 before parsing JSON. It then checks the TSV size, digest, row format, uniqueness and package count. Reject the file on any nonzero exit code.

To prevent rollback, pass the last accepted snapshot number via `--min-version`. The snapshot number determines the TSV filename. Release `v1.0.0` uses snapshot `2026121303`. Older signatures remain valid.

Check the key fingerprint against an independently trusted copy on first use and keep the verified key separately.

**SHA-256 · DER SubjectPublicKeyInfo**

```text
ec77f6c550441d419edf460076be907e712f8092608b7074d8adb663563ffc04
```
