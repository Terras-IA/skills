# Checklist: Kotlin / Android

> Gerado por `scripts/gerar_checklists.py` de `regras-upstream.toml` (cyr-ius/security-review, Apache 2.0). Não editar à mão.
> Registre cada item no relatório como `ok`, `problema`, `não se aplica` ou `não verificável`.

## KT-01 · Injection (SQL / command) (CWE-89)

rawQuery/execSQL, JDBC or JPA queries built with string templates instead of bound parameters; Runtime.exec or ProcessBuilder through a shell.

## KT-02 · Android components and intents (CWE-926)

Activities, services, receivers or providers exported without a permission, intents forwarded from extras (intent redirection), PendingIntent without FLAG_IMMUTABLE, deep links trusted without validation.

## KT-03 · WebView (CWE-749)

JavaScript enabled for untrusted content, addJavascriptInterface exposed to other origins, file or universal access from file URLs, shouldOverrideUrlLoading loading any URL.

## KT-04 · TLS and network (CWE-295)

Trust managers or host name verifiers that accept everything, cleartextTrafficPermitted, missing network security config or certificate pinning for sensitive APIs.

## KT-05 · Data storage and cryptography (CWE-312)

Secrets in SharedPreferences or files instead of the Android Keystore / EncryptedSharedPreferences, MODE_WORLD_READABLE, logs with personal data, ECB or static IVs, android:allowBackup on apps holding secrets.
