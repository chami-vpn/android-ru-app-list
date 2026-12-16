# Проверка выпуска

Скачайте TSV и `manifest.json` из [одного релиза](https://github.com/chami-vpn/android-ru-app-list/releases). Сохраните рядом [открытый ключ](catalog-public.pem) и выполните команду ниже в этой папке. Понадобятся Python 3 и OpenSSL.

Для автоматической проверки заранее сохраните доверенную копию ключа. SHA-256 открытого ключа в формате DER SubjectPublicKeyInfo равен `ec77f6c550441d419edf460076be907e712f8092608b7074d8adb663563ffc04`. Сверьте его с доверенной копией при первом подключении.

## Что подписано

В `manifest.json` два поля в Base64. Поле `payload` содержит исходные байты JSON, а `signature` — подпись ECDSA P-256 с SHA-256 в формате DER. Проверяйте декодированные байты до разбора JSON. При повторной сериализации они могут измениться.

Внутри `payload` хранится номер снимка `version`. Он задаёт имя файла TSV. Например, в релизе `v1.0.0` номер снимка равен `2026121303`.

## Проверка в терминале

```sh
python3 - <<'PY'
import base64, hashlib, json, subprocess, tempfile
from pathlib import Path

key = Path("catalog-public.pem")
der = subprocess.check_output(["openssl", "pkey", "-pubin", "-in", str(key), "-outform", "DER"])
if hashlib.sha256(der).hexdigest() != "ec77f6c550441d419edf460076be907e712f8092608b7074d8adb663563ffc04":
    raise SystemExit("Открытый ключ не совпадает")
manifest = json.loads(Path("manifest.json").read_bytes())
payload = base64.b64decode(manifest["payload"], validate=True)
signature = base64.b64decode(manifest["signature"], validate=True)

with tempfile.TemporaryDirectory() as tmp:
    sig = Path(tmp) / "signature.der"
    sig.write_bytes(signature)
    subprocess.run(["openssl", "dgst", "-sha256", "-verify", str(key),
                    "-signature", str(sig)], input=payload, check=True)

meta = json.loads(payload)
if meta["format"] != "chami-routing-v1" or type(meta["version"]) is not int:
    raise SystemExit("Неизвестный формат или номер снимка")
tsv = Path(str(meta["version"]) + ".tsv")
data = tsv.read_bytes()
if len(data) != meta["size"] or hashlib.sha256(data).hexdigest() != meta["sha256"]:
    raise SystemExit("Размер или SHA-256 файла не совпадает")
rows = data.decode("utf-8").splitlines()
if len(rows) != meta["packages"] or len({row.split("\t")[0] for row in rows}) != len(rows):
    raise SystemExit("Проверьте число пакетов и дубликаты")
print(f"{tsv.name} проверен, пакетов {len(rows)}")
PY
```

Для первого выпуска последняя строка должна быть `2026121303.tsv проверен, пакетов 728`. При ошибке не применяйте файл. Если обновляете сохранённый список, дополнительно сравните номер снимка с уже установленным. Подпись остаётся действительной и у прежних выпусков.

[Вернуться к описанию каталога](README.md)
