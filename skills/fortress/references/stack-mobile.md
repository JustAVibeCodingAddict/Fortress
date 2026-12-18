# Apps mobile (React Native, Expo, Flutter, Android, iOS)

- **O app não guarda segredo.** Qualquer string no binário pode ser extraída, mesmo ofuscada. Chave secreta de API fica no seu backend; o app só leva identificadores públicos (chave publicável, config do Firebase com regras corretas).
- **Toda regra de acesso fica no backend** ou nas regras do banco ([stack-supabase-firebase.md](stack-supabase-firebase.md)). Checagem no app é só experiência do usuário.
- **Tokens** no armazenamento seguro do sistema: Keychain (iOS) e Keystore (Android), via `expo-secure-store`, `react-native-keychain` ou `flutter_secure_storage`. Nunca em texto puro no `AsyncStorage`, `SharedPreferences` ou arquivo comum. Se a sessão for grande demais para o armazenamento seguro (caso da sessão do Supabase), cifre com uma chave guardada no armazenamento seguro e guarde só o texto cifrado no `AsyncStorage`.
- **Login social e OAuth** pelo navegador do sistema com PKCE, não por WebView embutida.
- **Tráfego só HTTPS:** mantenha o ATS (iOS) e desative *cleartext* no Android (`network_security_config`).
- ***Deep links*:** trate parâmetros como entrada não confiável; nenhuma ação sensível (pagar, apagar, trocar e-mail) só porque um link foi aberto. Prefira *App Links* / *Universal Links* verificados.
- **WebView:** carregue só conteúdo seu; não exponha pontes JavaScript-nativo para páginas de terceiros; desative acesso a arquivos se não precisar.
- **Logs:** sem tokens nem dados pessoais nos builds de produção.
- **Dados locais:** o mínimo no aparelho; banco local sensível cifrado; apague no logout.
- ***Certificate pinning*** só em risco Alto: protege contra interceptação, mas um certificado trocado sem atualizar o app derruba todos os usuários.
- **Atualizações OTA** (Expo Updates, CodePush): proteja a conta que publica (MFA) e, quando disponível, use assinatura de código.
- Para aprofundar: OWASP MASVS ([fontes.md](fontes.md)).
