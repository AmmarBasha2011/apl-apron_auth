Last updated: 2026-12-14

# مكتبة apron_auth للغة APL

مكتبة apron_auth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `apron_auth`.

## التثبيت

```
عمار مكتبة تحميل apron_auth
```

أو من داخل مشروعك:

```apl
استورد apron_auth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `apron_auth`، فلازم تكون متسطبة:

```
pip install apron-auth
```

## الكلمات اللي بتضيفها

**209 عنصراً عربياً** (الدوال: 140، الثوابت: 69).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ابرون_اوث_بروتوكولس_حالة_ستور` | `apron_auth.protocols.StateStore` | دالة |
| `ابرون_اوث_بروتوكولس_حالة_ستور_استهلك` | `apron_auth.protocols.StateStore.consume` | دالة |
| `ابرون_اوث_بروتوكولس_حالة_ستور_ساف` | `apron_auth.protocols.StateStore.save` | دالة |
| `ابرون_اوث_بروتوكولس_ريفوكاتيون_هاندلير` | `apron_auth.protocols.RevocationHandler` | دالة |
| `ابرون_اوث_بروتوكولس_ريفوكاتيون_هاندلير_ريفوك` | `apron_auth.protocols.RevocationHandler.revoke` | دالة |
| `ابرون_اوث_بروتوكولس_يدينتيتي_هاندلير` | `apron_auth.protocols.IdentityHandler` | دالة |
| `ابرون_اوث_بروتوكولس_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.protocols.IdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_اتلاسيان_اتلاسيان_يدينتيتي_هاندلير` | `apron_auth.providers.atlassian.AtlassianIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_اتلاسيان_اتلاسيان_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.atlassian.AtlassianIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_اتلاسيان_بريسيت` | `apron_auth.providers.atlassian.preset` | دالة |
| `ابرون_اوث_بروفيديرس_تيبيفورم_بريسيت` | `apron_auth.providers.typeform.preset` | دالة |
| `ابرون_اوث_بروفيديرس_تيبيفورم_تيبيفورم_يدينتيتي_هاندلير` | `apron_auth.providers.typeform.TypeformIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_تيبيفورم_تيبيفورم_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.typeform.TypeformIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_جوجل_بريسيت` | `apron_auth.providers.google.preset` | دالة |
| `ابرون_اوث_بروفيديرس_جوجل_جوجل_ريفوكاتيون_هاندلير` | `apron_auth.providers.google.GoogleRevocationHandler` | دالة |
| `ابرون_اوث_بروفيديرس_جوجل_جوجل_ريفوكاتيون_هاندلير_ريفوك` | `apron_auth.providers.google.GoogleRevocationHandler.revoke` | دالة |
| `ابرون_اوث_بروفيديرس_جوجل_جوجل_يدينتيتي_هاندلير` | `apron_auth.providers.google.GoogleIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_جوجل_جوجل_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.google.GoogleIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_جيثوب_بريسيت` | `apron_auth.providers.github.preset` | دالة |
| `ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_ريفوكاتيون_هاندلير` | `apron_auth.providers.github.GitHubRevocationHandler` | دالة |
| `ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_ريفوكاتيون_هاندلير_ريفوك` | `apron_auth.providers.github.GitHubRevocationHandler.revoke` | دالة |
| `ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_يدينتيتي_هاندلير` | `apron_auth.providers.github.GitHubIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.github.GitHubIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_ساليسفورك_بريسيت` | `apron_auth.providers.salesforce.preset` | دالة |
| `ابرون_اوث_بروفيديرس_ساليسفورك_ساليسفورك_يدينتيتي_هاندلير` | `apron_auth.providers.salesforce.SalesforceIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_ساليسفورك_ساليسفورك_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.salesforce.SalesforceIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_سلاك_بريسيت` | `apron_auth.providers.slack.preset` | دالة |
| `ابرون_اوث_بروفيديرس_سلاك_سلاك_ريفوكاتيون_هاندلير` | `apron_auth.providers.slack.SlackRevocationHandler` | دالة |
| `ابرون_اوث_بروفيديرس_سلاك_سلاك_ريفوكاتيون_هاندلير_ريفوك` | `apron_auth.providers.slack.SlackRevocationHandler.revoke` | دالة |
| `ابرون_اوث_بروفيديرس_سلاك_سلاك_يدينتيتي_هاندلير` | `apron_auth.providers.slack.SlackIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_سلاك_سلاك_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.slack.SlackIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_سلاك_سيجن_ين_بريسيت` | `apron_auth.providers.slack.sign_in_preset` | دالة |
| `ابرون_اوث_بروفيديرس_لينير_بريسيت` | `apron_auth.providers.linear.preset` | دالة |
| `ابرون_اوث_بروفيديرس_لينير_لينير_يدينتيتي_هاندلير` | `apron_auth.providers.linear.LinearIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_لينير_لينير_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.linear.LinearIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_ميكروسوفت_بريسيت` | `apron_auth.providers.microsoft.preset` | دالة |
| `ابرون_اوث_بروفيديرس_ميكروسوفت_ميكروسوفت_يدينتيتي_هاندلير` | `apron_auth.providers.microsoft.MicrosoftIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_ميكروسوفت_ميكروسوفت_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.microsoft.MicrosoftIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_نوتيون_بريسيت` | `apron_auth.providers.notion.preset` | دالة |
| `ابرون_اوث_بروفيديرس_نوتيون_نوتيون_ريفوكاتيون_هاندلير` | `apron_auth.providers.notion.NotionRevocationHandler` | دالة |
| `ابرون_اوث_بروفيديرس_نوتيون_نوتيون_ريفوكاتيون_هاندلير_ريفوك` | `apron_auth.providers.notion.NotionRevocationHandler.revoke` | دالة |
| `ابرون_اوث_بروفيديرس_نوتيون_نوتيون_يدينتيتي_هاندلير` | `apron_auth.providers.notion.NotionIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_نوتيون_نوتيون_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.notion.NotionIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_هوبسبوت_بريسيت` | `apron_auth.providers.hubspot.preset` | دالة |
| `ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_ريفوكاتيون_هاندلير` | `apron_auth.providers.hubspot.HubSpotRevocationHandler` | دالة |
| `ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_ريفوكاتيون_هاندلير_ريفوك` | `apron_auth.providers.hubspot.HubSpotRevocationHandler.revoke` | دالة |
| `ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_يدينتيتي_هاندلير` | `apron_auth.providers.hubspot.HubSpotIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.hubspot.HubSpotIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_ويدك_بريسيت` | `apron_auth.providers.oidc.preset` | دالة |
| `ابرون_اوث_بروفيديرس_ويدك_ديسكوفير` | `apron_auth.providers.oidc.discover` | دالة |
| `ابرون_اوث_بروفيديرس_ويدك_ديسكوفيري_ورل` | `apron_auth.providers.oidc.discovery_url` | دالة |
| `ابرون_اوث_بروفيديرس_ويدك_ويدك_يدينتيتي_هاندلير` | `apron_auth.providers.oidc.OidcIdentityHandler` | دالة |
| `ابرون_اوث_بروفيديرس_ويدك_ويدك_يدينتيتي_هاندلير_فيتش_يدينتيتي` | `apron_auth.providers.oidc.OidcIdentityHandler.fetch_identity` | دالة |
| `ابرون_اوث_بروفيديرس_ويدك_يدينتيتي_هاندلير` | `apron_auth.providers.oidc.identity_handler` | دالة |
| `ابرون_اوث_بك_جينيرات_كود_تشالينج` | `apron_auth.pkce.generate_code_challenge` | دالة |
| `ابرون_اوث_بك_جينيرات_كود_فيريفير` | `apron_auth.pkce.generate_code_verifier` | دالة |
| `ابرون_اوث_ستوريس_ميموري_حالة_ستور` | `apron_auth.stores.MemoryStateStore` | دالة |
| `ابرون_اوث_ستوريس_ميموري_حالة_ستور_استهلك` | `apron_auth.stores.MemoryStateStore.consume` | دالة |
| `ابرون_اوث_ستوريس_ميموري_حالة_ستور_ساف` | `apron_auth.stores.MemoryStateStore.save` | دالة |
| `ابرون_اوث_سكوبيس_اربط_سكوبيس` | `apron_auth.scopes.join_scopes` | دالة |
| `ابرون_اوث_سكوبيس_بارس_سكوب` | `apron_auth.scopes.parse_scope` | دالة |
| `ابرون_اوث_سكوبيس_ريسولف_يمبليسيت_سكوبيس` | `apron_auth.scopes.resolve_implicit_scopes` | دالة |
| `ابرون_اوث_سكوبيس_سكوب_كلمات` | `apron_auth.scopes.scope_words` | دالة |
| `ابرون_اوث_سكوبيس_سكوب_كلمات_ين_وردير` | `apron_auth.scopes.scope_words_in_order` | دالة |
| `ابرون_اوث_كلينت_O_اوث_كلينت` | `apron_auth.client.OAuthClient` | دالة |
| `ابرون_اوث_كلينت_O_اوث_كلينت_جلب_اوثوريزاتيون_ورل` | `apron_auth.client.OAuthClient.get_authorization_url` | دالة |
| `ابرون_اوث_كلينت_O_اوث_كلينت_يكستشانج_كود` | `apron_auth.client.OAuthClient.exchange_code` | دالة |
| `ابرون_اوث_كلينت_ستوريد_حالة_كلينت` | `apron_auth.client.StoredStateClient` | دالة |
| `ابرون_اوث_كلينت_ستوريد_حالة_كلينت_جلب_اوثوريزاتيون_ورل` | `apron_auth.client.StoredStateClient.get_authorization_url` | دالة |
| `ابرون_اوث_كلينت_ستوريد_حالة_كلينت_يكستشانج_كود` | `apron_auth.client.StoredStateClient.exchange_code` | دالة |
| `ابرون_اوث_مكب_إلى_بروفيدير_إعداد` | `apron_auth.mcp.to_provider_config` | دالة |
| `ابرون_اوث_مكب_ديسكوفير` | `apron_auth.mcp.discover` | دالة |
| `ابرون_اوث_مكب_ريجيستير_كلينت` | `apron_auth.mcp.register_client` | دالة |
| `ابرون_اوث_مكب_سيمد_كلينت_يد` | `apron_auth.mcp.cimd_client_id` | دالة |
| `ابرون_اوث_موديلس_O_اوث_بيندينج_حالة` | `apron_auth.models.OAuthPendingState` | دالة |
| `ابرون_اوث_موديلس_ابليكاتيون_نوع` | `apron_auth.models.ApplicationType` | دالة |
| `ابرون_اوث_موديلس_اوثوريزاتيون_رد_نداء` | `apron_auth.models.AuthorizationCallback` | دالة |
| `ابرون_اوث_موديلس_اوثوريزاتيون_رد_نداء_فروم_كويري` | `apron_auth.models.AuthorizationCallback.from_query` | دالة |
| `ابرون_اوث_موديلس_باسيك_اوث_كريدينتيال` | `apron_auth.models.BasicAuthCredential` | دالة |
| `ابرون_اوث_موديلس_بروسير_باوند_اوثوريزاتيون` | `apron_auth.models.BrowserBoundAuthorization` | دالة |
| `ابرون_اوث_موديلس_بروفيدير` | `apron_auth.models.Provider` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_إعداد` | `apron_auth.models.ProviderConfig` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_إعداد_باسيك_اوث` | `apron_auth.models.ProviderConfig.basic_auth` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_إعداد_بيرميتس_ريفوكاتيون_عند` | `apron_auth.models.ProviderConfig.permits_revocation_at` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_إعداد_ريسولف_يمبليسيت_سكوبيس` | `apron_auth.models.ProviderConfig.resolve_implicit_scopes` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_إعداد_فاليدات_يسوير` | `apron_auth.models.ProviderConfig.validate_issuer` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_إعداد_ويث_تشانجيس` | `apron_auth.models.ProviderConfig.with_changes` | دالة |
| `ابرون_اوث_موديلس_بروفيدير_فاكتس` | `apron_auth.models.ProviderFacts` | دالة |
| `ابرون_اوث_موديلس_توكين_ضبط` | `apron_auth.models.TokenSet` | دالة |
| `ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود` | `apron_auth.models.TokenEndpointAuthMethod` | دالة |
| `ابرون_اوث_موديلس_تينانسي_كونتيكست` | `apron_auth.models.TenancyContext` | دالة |
| `ابرون_اوث_موديلس_سكوب_ميتاداتا` | `apron_auth.models.ScopeMetadata` | دالة |
| `ابرون_اوث_موديلس_سيرفير_ميتاداتا` | `apron_auth.models.ServerMetadata` | دالة |
| `ابرون_اوث_موديلس_سيكريت_توكين` | `apron_auth.models.SecretToken` | دالة |
| `ابرون_اوث_موديلس_فريش_توكين_ضبط` | `apron_auth.models.FreshTokenSet` | دالة |
| `ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_انسخ` | `apron_auth.models.FreshTokenSet.model_copy` | دالة |
| `ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_فاليدات` | `apron_auth.models.FreshTokenSet.model_validate` | دالة |
| `ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_فاليدات_جسون` | `apron_auth.models.FreshTokenSet.model_validate_json` | دالة |
| `ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_فاليدات_سترينجس` | `apron_auth.models.FreshTokenSet.model_validate_strings` | دالة |
| `ابرون_اوث_موديلس_فريش_توكين_ضبط_ويث_تشانجيس` | `apron_auth.models.FreshTokenSet.with_changes` | دالة |
| `ابرون_اوث_موديلس_كلينت_ريجيستراتيون` | `apron_auth.models.ClientRegistration` | دالة |
| `ابرون_اوث_موديلس_مهلة_بوليسي` | `apron_auth.models.TimeoutPolicy` | دالة |
| `ابرون_اوث_موديلس_وركلود_يسوير` | `apron_auth.models.WorkloadIssuer` | دالة |
| `ابرون_اوث_موديلس_ورل_ترانسبورت` | `apron_auth.models.UrlTransport` | دالة |
| `ابرون_اوث_موديلس_ورل_فيلد` | `apron_auth.models.UrlField` | دالة |
| `ابرون_اوث_موديلس_وسير_توكين` | `apron_auth.models.UserToken` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_بروفيل` | `apron_auth.models.IdentityProfile` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_بروفيل_دومين_ونينج_تينانسيس` | `apron_auth.models.IdentityProfile.domain_owning_tenancies` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_بروفيل_فيريفيد_يميل` | `apron_auth.models.IdentityProfile.verified_email` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_بروفيل_ونس_دومين` | `apron_auth.models.IdentityProfile.owns_domain` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_بروفيل_يدينتيتي_مفتاح` | `apron_auth.models.IdentityProfile.identity_key` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_ماتيريال` | `apron_auth.models.IdentityMaterial` | دالة |
| `ابرون_اوث_موديلس_يدينتيتي_ماتيريال_فروم_توكين_ضبط` | `apron_auth.models.IdentityMaterial.from_token_set` | دالة |
| `ابرون_اوث_وركلود_فيريفيد_وركلود_توكين` | `apron_auth.workload.VerifiedWorkloadToken` | دالة |
| `ابرون_اوث_وركلود_فيريفيد_وركلود_توكين_اكسيبت` | `apron_auth.workload.VerifiedWorkloadToken.accept` | دالة |
| `ابرون_اوث_وركلود_وركلود_توكين_فيريفير` | `apron_auth.workload.WorkloadTokenVerifier` | دالة |
| `ابرون_اوث_وركلود_وركلود_توكين_فيريفير_تشيك` | `apron_auth.workload.WorkloadTokenVerifier.check` | دالة |
| `ابرون_اوث_وركلود_وركلود_توكين_فيريفير_فيريفي` | `apron_auth.workload.WorkloadTokenVerifier.verify` | دالة |
| `ابرون_اوث_وركلود_وركلود_يدينتيتي` | `apron_auth.workload.WorkloadIdentity` | دالة |
| `ابرون_اوث_يرورس_O_اوث_خطأ` | `apron_auth.errors.OAuthError` | دالة |
| `ابرون_اوث_يرورس_اوثوريزاتيون_ريسبونس_خطأ` | `apron_auth.errors.AuthorizationResponseError` | دالة |
| `ابرون_اوث_يرورس_توكين_ريفريش_خطأ` | `apron_auth.errors.TokenRefreshError` | دالة |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_خطأ` | `apron_auth.errors.TokenValidationError` | دالة |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون` | `apron_auth.errors.TokenValidationReason` | دالة |
| `ابرون_اوث_يرورس_توكين_منتهي_خطأ` | `apron_auth.errors.TokenExpiredError` | دالة |
| `ابرون_اوث_يرورس_توكين_يكستشانج_خطأ` | `apron_auth.errors.TokenExchangeError` | دالة |
| `ابرون_اوث_يرورس_توكين_يندبوينت_خطأ` | `apron_auth.errors.TokenEndpointError` | دالة |
| `ابرون_اوث_يرورس_حالة_خطأ` | `apron_auth.errors.StateError` | دالة |
| `ابرون_اوث_يرورس_ريفوكاتيون_خطأ` | `apron_auth.errors.RevocationError` | دالة |
| `ابرون_اوث_يرورس_فيلور_كيند` | `apron_auth.errors.FailureKind` | دالة |
| `ابرون_اوث_يرورس_كونفيجوراتيون_خطأ` | `apron_auth.errors.ConfigurationError` | دالة |
| `ابرون_اوث_يرورس_مكب_ديسكوفيري_خطأ` | `apron_auth.errors.McpDiscoveryError` | دالة |
| `ابرون_اوث_يرورس_مكب_ريجيستراتيون_خطأ` | `apron_auth.errors.McpRegistrationError` | دالة |
| `ابرون_اوث_يرورس_نونك_فاليداتيون_خطأ` | `apron_auth.errors.NonceValidationError` | دالة |
| `ابرون_اوث_يرورس_ويدك_ديسكوفيري_خطأ` | `apron_auth.errors.OidcDiscoveryError` | دالة |
| `ابرون_اوث_يرورس_يد_توكين_فاليداتيون_خطأ` | `apron_auth.errors.IdTokenValidationError` | دالة |
| `ابرون_اوث_يرورس_يدينتيتي_سكوب_نوت_جرانتيد_خطأ` | `apron_auth.errors.IdentityScopeNotGrantedError` | دالة |
| `ابرون_اوث_يرورس_يدينتيتي_فيتش_خطأ` | `apron_auth.errors.IdentityFetchError` | دالة |
| `ابرون_اوث_يرورس_يدينتيتي_نوت_سوبورتيد_خطأ` | `apron_auth.errors.IdentityNotSupportedError` | دالة |
| `ابرون_اوث_يرورس_يسوير_فاليداتيون_خطأ` | `apron_auth.errors.IssuerValidationError` | دالة |
| `ابرون_اوث_بروتوكولس_TYPE_تشيكينج` | `apron_auth.protocols.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_بروفيديرس_اتلاسيان_TYPE_تشيكينج` | `apron_auth.providers.atlassian.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_بروفيديرس_تيبيفورم_TYPE_تشيكينج` | `apron_auth.providers.typeform.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_بروفيديرس_ساليسفورك_TYPE_تشيكينج` | `apron_auth.providers.salesforce.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_بروفيديرس_لينير_TYPE_تشيكينج` | `apron_auth.providers.linear.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_بروفيديرس_ميكروسوفت_CLOCK_SKEW_ثوانٍ` | `apron_auth.providers.microsoft.CLOCK_SKEW_SECONDS` | ثابت |
| `ابرون_اوث_بروفيديرس_ميكروسوفت_TYPE_تشيكينج` | `apron_auth.providers.microsoft.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_بروفيديرس_نوتيون_نوتيون_ريفوكاتيون_URL` | `apron_auth.providers.notion.NOTION_REVOCATION_URL` | ثابت |
| `ابرون_اوث_بروفيديرس_ويدك_CLOCK_SKEW_ثوانٍ` | `apron_auth.providers.oidc.CLOCK_SKEW_SECONDS` | ثابت |
| `ابرون_اوث_بروفيديرس_ويدك_TYPE_تشيكينج` | `apron_auth.providers.oidc.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_تيمبوراريلي_ونافيلابل` | `apron_auth.TEMPORARILY_UNAVAILABLE` | ثابت |
| `ابرون_اوث_ستوريس_TYPE_تشيكينج` | `apron_auth.stores.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_ستوريس_افتراضي_MAX_AGE_ثوانٍ` | `apron_auth.stores.DEFAULT_MAX_AGE_SECONDS` | ثابت |
| `ابرون_اوث_سكوبيس_TYPE_تشيكينج` | `apron_auth.scopes.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_سيرفير_ERROR` | `apron_auth.SERVER_ERROR` | ثابت |
| `ابرون_اوث_كلينت_CLOCK_SKEW_ثوانٍ` | `apron_auth.client.CLOCK_SKEW_SECONDS` | ثابت |
| `ابرون_اوث_كلينت_TYPE_تشيكينج` | `apron_auth.client.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_كلينت_تيمبوراريلي_ونافيلابل` | `apron_auth.client.TEMPORARILY_UNAVAILABLE` | ثابت |
| `ابرون_اوث_كلينت_سيرفير_ERROR` | `apron_auth.client.SERVER_ERROR` | ثابت |
| `ابرون_اوث_موديلس_ابليكاتيون_نوع_WEB` | `apron_auth.models.ApplicationType.WEB` | ثابت |
| `ابرون_اوث_موديلس_ابليكاتيون_نوع_ناتيف` | `apron_auth.models.ApplicationType.NATIVE` | ثابت |
| `ابرون_اوث_موديلس_افتراضي_MAX_AGE_ثوانٍ` | `apron_auth.models.DEFAULT_MAX_AGE_SECONDS` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_SLACK` | `apron_auth.models.Provider.SLACK` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_اتلاسيان` | `apron_auth.models.Provider.ATLASSIAN` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_تيبيفورم` | `apron_auth.models.Provider.TYPEFORM` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_جوجل` | `apron_auth.models.Provider.GOOGLE` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_جيثوب` | `apron_auth.models.Provider.GITHUB` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_ساليسفورك` | `apron_auth.models.Provider.SALESFORCE` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_لينير` | `apron_auth.models.Provider.LINEAR` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_ميكروسوفت` | `apron_auth.models.Provider.MICROSOFT` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_نوتيون` | `apron_auth.models.Provider.NOTION` | ثابت |
| `ابرون_اوث_موديلس_بروفيدير_هوبسبوت` | `apron_auth.models.Provider.HUBSPOT` | ثابت |
| `ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود_NONE` | `apron_auth.models.TokenEndpointAuthMethod.NONE` | ثابت |
| `ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود_كلينت_سيكريت_BASIC` | `apron_auth.models.TokenEndpointAuthMethod.CLIENT_SECRET_BASIC` | ثابت |
| `ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود_كلينت_سيكريت_POST` | `apron_auth.models.TokenEndpointAuthMethod.CLIENT_SECRET_POST` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_JWKS_URL` | `apron_auth.models.UrlField.JWKS_URL` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_TOKEN_URL` | `apron_auth.models.UrlField.TOKEN_URL` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_اوثوريز_URL` | `apron_auth.models.UrlField.AUTHORIZE_URL` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_ريجيستراتيون_URL` | `apron_auth.models.UrlField.REGISTRATION_URL` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_ريديريكت_URI` | `apron_auth.models.UrlField.REDIRECT_URI` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_ريساورك` | `apron_auth.models.UrlField.RESOURCE` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_ريفوكاتيون_URL` | `apron_auth.models.UrlField.REVOCATION_URL` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_وسيرينفو_URL` | `apron_auth.models.UrlField.USERINFO_URL` | ثابت |
| `ابرون_اوث_موديلس_ورل_فيلد_يسوير` | `apron_auth.models.UrlField.ISSUER` | ثابت |
| `ابرون_اوث_وركلود_CLOCK_SKEW_ثوانٍ` | `apron_auth.workload.CLOCK_SKEW_SECONDS` | ثابت |
| `ابرون_اوث_وركلود_TYPE_تشيكينج` | `apron_auth.workload.TYPE_CHECKING` | ثابت |
| `ابرون_اوث_وناوثوريزيد_كلينت` | `apron_auth.UNAUTHORIZED_CLIENT` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_اودينك` | `apron_auth.errors.TokenValidationReason.AUDIENCE` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_سيجناتور` | `apron_auth.errors.TokenValidationReason.SIGNATURE` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_كليمس` | `apron_auth.errors.TokenValidationReason.CLAIMS` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_مالفورميد` | `apron_auth.errors.TokenValidationReason.MALFORMED` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_منتهي` | `apron_auth.errors.TokenValidationReason.EXPIRED` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_ونسوبورتيد` | `apron_auth.errors.TokenValidationReason.UNSUPPORTED` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_ونكنون_KEY` | `apron_auth.errors.TokenValidationReason.UNKNOWN_KEY` | ثابت |
| `ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_ونكنون_يسوير` | `apron_auth.errors.TokenValidationReason.UNKNOWN_ISSUER` | ثابت |
| `ابرون_اوث_يرورس_تيمبوراريلي_ونافيلابل` | `apron_auth.errors.TEMPORARILY_UNAVAILABLE` | ثابت |
| `ابرون_اوث_يرورس_سيرفير_ERROR` | `apron_auth.errors.SERVER_ERROR` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_ريجيكتيد` | `apron_auth.errors.FailureKind.REJECTED` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_ريفوسيد` | `apron_auth.errors.FailureKind.REFUSED` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_سيرفير_ERROR` | `apron_auth.errors.FailureKind.SERVER_ERROR` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_كونفيجوراتيون` | `apron_auth.errors.FailureKind.CONFIGURATION` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_مهلة` | `apron_auth.errors.FailureKind.TIMEOUT` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_ونريتشابل` | `apron_auth.errors.FailureKind.UNREACHABLE` | ثابت |
| `ابرون_اوث_يرورس_فيلور_كيند_ونيكسبيكتيد` | `apron_auth.errors.FailureKind.UNEXPECTED` | ثابت |
| `ابرون_اوث_يرورس_وناوثوريزيد_كلينت` | `apron_auth.errors.UNAUTHORIZED_CLIENT` | ثابت |
| `ابرون_اوث_يرورس_ينفاليد_GRANT` | `apron_auth.errors.INVALID_GRANT` | ثابت |
| `ابرون_اوث_يرورس_ينفاليد_كلينت` | `apron_auth.errors.INVALID_CLIENT` | ثابت |
| `ابرون_اوث_ينفاليد_GRANT` | `apron_auth.INVALID_GRANT` | ثابت |
| `ابرون_اوث_ينفاليد_كلينت` | `apron_auth.INVALID_CLIENT` | ثابت |
