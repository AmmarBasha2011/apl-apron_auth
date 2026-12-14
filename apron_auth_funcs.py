"""مولّد تلقائياً — مكتبة apron_auth لـ APL.

مكتبة apron_auth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apron_auth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APRON_AUTH_FUNCS = {
    "ابرون_اوث_بروتوكولس_حالة_ستور": "apron_auth.protocols.StateStore",
    "ابرون_اوث_بروتوكولس_حالة_ستور_استهلك": "apron_auth.protocols.StateStore.consume",
    "ابرون_اوث_بروتوكولس_حالة_ستور_ساف": "apron_auth.protocols.StateStore.save",
    "ابرون_اوث_بروتوكولس_ريفوكاتيون_هاندلير": "apron_auth.protocols.RevocationHandler",
    "ابرون_اوث_بروتوكولس_ريفوكاتيون_هاندلير_ريفوك": "apron_auth.protocols.RevocationHandler.revoke",
    "ابرون_اوث_بروتوكولس_يدينتيتي_هاندلير": "apron_auth.protocols.IdentityHandler",
    "ابرون_اوث_بروتوكولس_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.protocols.IdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_اتلاسيان_اتلاسيان_يدينتيتي_هاندلير": "apron_auth.providers.atlassian.AtlassianIdentityHandler",
    "ابرون_اوث_بروفيديرس_اتلاسيان_اتلاسيان_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.atlassian.AtlassianIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_اتلاسيان_بريسيت": "apron_auth.providers.atlassian.preset",
    "ابرون_اوث_بروفيديرس_تيبيفورم_بريسيت": "apron_auth.providers.typeform.preset",
    "ابرون_اوث_بروفيديرس_تيبيفورم_تيبيفورم_يدينتيتي_هاندلير": "apron_auth.providers.typeform.TypeformIdentityHandler",
    "ابرون_اوث_بروفيديرس_تيبيفورم_تيبيفورم_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.typeform.TypeformIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_جوجل_بريسيت": "apron_auth.providers.google.preset",
    "ابرون_اوث_بروفيديرس_جوجل_جوجل_ريفوكاتيون_هاندلير": "apron_auth.providers.google.GoogleRevocationHandler",
    "ابرون_اوث_بروفيديرس_جوجل_جوجل_ريفوكاتيون_هاندلير_ريفوك": "apron_auth.providers.google.GoogleRevocationHandler.revoke",
    "ابرون_اوث_بروفيديرس_جوجل_جوجل_يدينتيتي_هاندلير": "apron_auth.providers.google.GoogleIdentityHandler",
    "ابرون_اوث_بروفيديرس_جوجل_جوجل_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.google.GoogleIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_جيثوب_بريسيت": "apron_auth.providers.github.preset",
    "ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_ريفوكاتيون_هاندلير": "apron_auth.providers.github.GitHubRevocationHandler",
    "ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_ريفوكاتيون_هاندلير_ريفوك": "apron_auth.providers.github.GitHubRevocationHandler.revoke",
    "ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_يدينتيتي_هاندلير": "apron_auth.providers.github.GitHubIdentityHandler",
    "ابرون_اوث_بروفيديرس_جيثوب_جيت_هوب_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.github.GitHubIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_ساليسفورك_بريسيت": "apron_auth.providers.salesforce.preset",
    "ابرون_اوث_بروفيديرس_ساليسفورك_ساليسفورك_يدينتيتي_هاندلير": "apron_auth.providers.salesforce.SalesforceIdentityHandler",
    "ابرون_اوث_بروفيديرس_ساليسفورك_ساليسفورك_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.salesforce.SalesforceIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_سلاك_بريسيت": "apron_auth.providers.slack.preset",
    "ابرون_اوث_بروفيديرس_سلاك_سلاك_ريفوكاتيون_هاندلير": "apron_auth.providers.slack.SlackRevocationHandler",
    "ابرون_اوث_بروفيديرس_سلاك_سلاك_ريفوكاتيون_هاندلير_ريفوك": "apron_auth.providers.slack.SlackRevocationHandler.revoke",
    "ابرون_اوث_بروفيديرس_سلاك_سلاك_يدينتيتي_هاندلير": "apron_auth.providers.slack.SlackIdentityHandler",
    "ابرون_اوث_بروفيديرس_سلاك_سلاك_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.slack.SlackIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_سلاك_سيجن_ين_بريسيت": "apron_auth.providers.slack.sign_in_preset",
    "ابرون_اوث_بروفيديرس_لينير_بريسيت": "apron_auth.providers.linear.preset",
    "ابرون_اوث_بروفيديرس_لينير_لينير_يدينتيتي_هاندلير": "apron_auth.providers.linear.LinearIdentityHandler",
    "ابرون_اوث_بروفيديرس_لينير_لينير_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.linear.LinearIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_ميكروسوفت_بريسيت": "apron_auth.providers.microsoft.preset",
    "ابرون_اوث_بروفيديرس_ميكروسوفت_ميكروسوفت_يدينتيتي_هاندلير": "apron_auth.providers.microsoft.MicrosoftIdentityHandler",
    "ابرون_اوث_بروفيديرس_ميكروسوفت_ميكروسوفت_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.microsoft.MicrosoftIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_نوتيون_بريسيت": "apron_auth.providers.notion.preset",
    "ابرون_اوث_بروفيديرس_نوتيون_نوتيون_ريفوكاتيون_هاندلير": "apron_auth.providers.notion.NotionRevocationHandler",
    "ابرون_اوث_بروفيديرس_نوتيون_نوتيون_ريفوكاتيون_هاندلير_ريفوك": "apron_auth.providers.notion.NotionRevocationHandler.revoke",
    "ابرون_اوث_بروفيديرس_نوتيون_نوتيون_يدينتيتي_هاندلير": "apron_auth.providers.notion.NotionIdentityHandler",
    "ابرون_اوث_بروفيديرس_نوتيون_نوتيون_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.notion.NotionIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_هوبسبوت_بريسيت": "apron_auth.providers.hubspot.preset",
    "ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_ريفوكاتيون_هاندلير": "apron_auth.providers.hubspot.HubSpotRevocationHandler",
    "ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_ريفوكاتيون_هاندلير_ريفوك": "apron_auth.providers.hubspot.HubSpotRevocationHandler.revoke",
    "ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_يدينتيتي_هاندلير": "apron_auth.providers.hubspot.HubSpotIdentityHandler",
    "ابرون_اوث_بروفيديرس_هوبسبوت_هوب_سبوت_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.hubspot.HubSpotIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_ويدك_بريسيت": "apron_auth.providers.oidc.preset",
    "ابرون_اوث_بروفيديرس_ويدك_ديسكوفير": "apron_auth.providers.oidc.discover",
    "ابرون_اوث_بروفيديرس_ويدك_ديسكوفيري_ورل": "apron_auth.providers.oidc.discovery_url",
    "ابرون_اوث_بروفيديرس_ويدك_ويدك_يدينتيتي_هاندلير": "apron_auth.providers.oidc.OidcIdentityHandler",
    "ابرون_اوث_بروفيديرس_ويدك_ويدك_يدينتيتي_هاندلير_فيتش_يدينتيتي": "apron_auth.providers.oidc.OidcIdentityHandler.fetch_identity",
    "ابرون_اوث_بروفيديرس_ويدك_يدينتيتي_هاندلير": "apron_auth.providers.oidc.identity_handler",
    "ابرون_اوث_بك_جينيرات_كود_تشالينج": "apron_auth.pkce.generate_code_challenge",
    "ابرون_اوث_بك_جينيرات_كود_فيريفير": "apron_auth.pkce.generate_code_verifier",
    "ابرون_اوث_ستوريس_ميموري_حالة_ستور": "apron_auth.stores.MemoryStateStore",
    "ابرون_اوث_ستوريس_ميموري_حالة_ستور_استهلك": "apron_auth.stores.MemoryStateStore.consume",
    "ابرون_اوث_ستوريس_ميموري_حالة_ستور_ساف": "apron_auth.stores.MemoryStateStore.save",
    "ابرون_اوث_سكوبيس_اربط_سكوبيس": "apron_auth.scopes.join_scopes",
    "ابرون_اوث_سكوبيس_بارس_سكوب": "apron_auth.scopes.parse_scope",
    "ابرون_اوث_سكوبيس_ريسولف_يمبليسيت_سكوبيس": "apron_auth.scopes.resolve_implicit_scopes",
    "ابرون_اوث_سكوبيس_سكوب_كلمات": "apron_auth.scopes.scope_words",
    "ابرون_اوث_سكوبيس_سكوب_كلمات_ين_وردير": "apron_auth.scopes.scope_words_in_order",
    "ابرون_اوث_كلينت_O_اوث_كلينت": "apron_auth.client.OAuthClient",
    "ابرون_اوث_كلينت_O_اوث_كلينت_جلب_اوثوريزاتيون_ورل": "apron_auth.client.OAuthClient.get_authorization_url",
    "ابرون_اوث_كلينت_O_اوث_كلينت_يكستشانج_كود": "apron_auth.client.OAuthClient.exchange_code",
    "ابرون_اوث_كلينت_ستوريد_حالة_كلينت": "apron_auth.client.StoredStateClient",
    "ابرون_اوث_كلينت_ستوريد_حالة_كلينت_جلب_اوثوريزاتيون_ورل": "apron_auth.client.StoredStateClient.get_authorization_url",
    "ابرون_اوث_كلينت_ستوريد_حالة_كلينت_يكستشانج_كود": "apron_auth.client.StoredStateClient.exchange_code",
    "ابرون_اوث_مكب_إلى_بروفيدير_إعداد": "apron_auth.mcp.to_provider_config",
    "ابرون_اوث_مكب_ديسكوفير": "apron_auth.mcp.discover",
    "ابرون_اوث_مكب_ريجيستير_كلينت": "apron_auth.mcp.register_client",
    "ابرون_اوث_مكب_سيمد_كلينت_يد": "apron_auth.mcp.cimd_client_id",
    "ابرون_اوث_موديلس_O_اوث_بيندينج_حالة": "apron_auth.models.OAuthPendingState",
    "ابرون_اوث_موديلس_ابليكاتيون_نوع": "apron_auth.models.ApplicationType",
    "ابرون_اوث_موديلس_اوثوريزاتيون_رد_نداء": "apron_auth.models.AuthorizationCallback",
    "ابرون_اوث_موديلس_اوثوريزاتيون_رد_نداء_فروم_كويري": "apron_auth.models.AuthorizationCallback.from_query",
    "ابرون_اوث_موديلس_باسيك_اوث_كريدينتيال": "apron_auth.models.BasicAuthCredential",
    "ابرون_اوث_موديلس_بروسير_باوند_اوثوريزاتيون": "apron_auth.models.BrowserBoundAuthorization",
    "ابرون_اوث_موديلس_بروفيدير": "apron_auth.models.Provider",
    "ابرون_اوث_موديلس_بروفيدير_إعداد": "apron_auth.models.ProviderConfig",
    "ابرون_اوث_موديلس_بروفيدير_إعداد_باسيك_اوث": "apron_auth.models.ProviderConfig.basic_auth",
    "ابرون_اوث_موديلس_بروفيدير_إعداد_بيرميتس_ريفوكاتيون_عند": "apron_auth.models.ProviderConfig.permits_revocation_at",
    "ابرون_اوث_موديلس_بروفيدير_إعداد_ريسولف_يمبليسيت_سكوبيس": "apron_auth.models.ProviderConfig.resolve_implicit_scopes",
    "ابرون_اوث_موديلس_بروفيدير_إعداد_فاليدات_يسوير": "apron_auth.models.ProviderConfig.validate_issuer",
    "ابرون_اوث_موديلس_بروفيدير_إعداد_ويث_تشانجيس": "apron_auth.models.ProviderConfig.with_changes",
    "ابرون_اوث_موديلس_بروفيدير_فاكتس": "apron_auth.models.ProviderFacts",
    "ابرون_اوث_موديلس_توكين_ضبط": "apron_auth.models.TokenSet",
    "ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود": "apron_auth.models.TokenEndpointAuthMethod",
    "ابرون_اوث_موديلس_تينانسي_كونتيكست": "apron_auth.models.TenancyContext",
    "ابرون_اوث_موديلس_سكوب_ميتاداتا": "apron_auth.models.ScopeMetadata",
    "ابرون_اوث_موديلس_سيرفير_ميتاداتا": "apron_auth.models.ServerMetadata",
    "ابرون_اوث_موديلس_سيكريت_توكين": "apron_auth.models.SecretToken",
    "ابرون_اوث_موديلس_فريش_توكين_ضبط": "apron_auth.models.FreshTokenSet",
    "ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_انسخ": "apron_auth.models.FreshTokenSet.model_copy",
    "ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_فاليدات": "apron_auth.models.FreshTokenSet.model_validate",
    "ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_فاليدات_جسون": "apron_auth.models.FreshTokenSet.model_validate_json",
    "ابرون_اوث_موديلس_فريش_توكين_ضبط_موديل_فاليدات_سترينجس": "apron_auth.models.FreshTokenSet.model_validate_strings",
    "ابرون_اوث_موديلس_فريش_توكين_ضبط_ويث_تشانجيس": "apron_auth.models.FreshTokenSet.with_changes",
    "ابرون_اوث_موديلس_كلينت_ريجيستراتيون": "apron_auth.models.ClientRegistration",
    "ابرون_اوث_موديلس_مهلة_بوليسي": "apron_auth.models.TimeoutPolicy",
    "ابرون_اوث_موديلس_وركلود_يسوير": "apron_auth.models.WorkloadIssuer",
    "ابرون_اوث_موديلس_ورل_ترانسبورت": "apron_auth.models.UrlTransport",
    "ابرون_اوث_موديلس_ورل_فيلد": "apron_auth.models.UrlField",
    "ابرون_اوث_موديلس_وسير_توكين": "apron_auth.models.UserToken",
    "ابرون_اوث_موديلس_يدينتيتي_بروفيل": "apron_auth.models.IdentityProfile",
    "ابرون_اوث_موديلس_يدينتيتي_بروفيل_دومين_ونينج_تينانسيس": "apron_auth.models.IdentityProfile.domain_owning_tenancies",
    "ابرون_اوث_موديلس_يدينتيتي_بروفيل_فيريفيد_يميل": "apron_auth.models.IdentityProfile.verified_email",
    "ابرون_اوث_موديلس_يدينتيتي_بروفيل_ونس_دومين": "apron_auth.models.IdentityProfile.owns_domain",
    "ابرون_اوث_موديلس_يدينتيتي_بروفيل_يدينتيتي_مفتاح": "apron_auth.models.IdentityProfile.identity_key",
    "ابرون_اوث_موديلس_يدينتيتي_ماتيريال": "apron_auth.models.IdentityMaterial",
    "ابرون_اوث_موديلس_يدينتيتي_ماتيريال_فروم_توكين_ضبط": "apron_auth.models.IdentityMaterial.from_token_set",
    "ابرون_اوث_وركلود_فيريفيد_وركلود_توكين": "apron_auth.workload.VerifiedWorkloadToken",
    "ابرون_اوث_وركلود_فيريفيد_وركلود_توكين_اكسيبت": "apron_auth.workload.VerifiedWorkloadToken.accept",
    "ابرون_اوث_وركلود_وركلود_توكين_فيريفير": "apron_auth.workload.WorkloadTokenVerifier",
    "ابرون_اوث_وركلود_وركلود_توكين_فيريفير_تشيك": "apron_auth.workload.WorkloadTokenVerifier.check",
    "ابرون_اوث_وركلود_وركلود_توكين_فيريفير_فيريفي": "apron_auth.workload.WorkloadTokenVerifier.verify",
    "ابرون_اوث_وركلود_وركلود_يدينتيتي": "apron_auth.workload.WorkloadIdentity",
    "ابرون_اوث_يرورس_O_اوث_خطأ": "apron_auth.errors.OAuthError",
    "ابرون_اوث_يرورس_اوثوريزاتيون_ريسبونس_خطأ": "apron_auth.errors.AuthorizationResponseError",
    "ابرون_اوث_يرورس_توكين_ريفريش_خطأ": "apron_auth.errors.TokenRefreshError",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_خطأ": "apron_auth.errors.TokenValidationError",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون": "apron_auth.errors.TokenValidationReason",
    "ابرون_اوث_يرورس_توكين_منتهي_خطأ": "apron_auth.errors.TokenExpiredError",
    "ابرون_اوث_يرورس_توكين_يكستشانج_خطأ": "apron_auth.errors.TokenExchangeError",
    "ابرون_اوث_يرورس_توكين_يندبوينت_خطأ": "apron_auth.errors.TokenEndpointError",
    "ابرون_اوث_يرورس_حالة_خطأ": "apron_auth.errors.StateError",
    "ابرون_اوث_يرورس_ريفوكاتيون_خطأ": "apron_auth.errors.RevocationError",
    "ابرون_اوث_يرورس_فيلور_كيند": "apron_auth.errors.FailureKind",
    "ابرون_اوث_يرورس_كونفيجوراتيون_خطأ": "apron_auth.errors.ConfigurationError",
    "ابرون_اوث_يرورس_مكب_ديسكوفيري_خطأ": "apron_auth.errors.McpDiscoveryError",
    "ابرون_اوث_يرورس_مكب_ريجيستراتيون_خطأ": "apron_auth.errors.McpRegistrationError",
    "ابرون_اوث_يرورس_نونك_فاليداتيون_خطأ": "apron_auth.errors.NonceValidationError",
    "ابرون_اوث_يرورس_ويدك_ديسكوفيري_خطأ": "apron_auth.errors.OidcDiscoveryError",
    "ابرون_اوث_يرورس_يد_توكين_فاليداتيون_خطأ": "apron_auth.errors.IdTokenValidationError",
    "ابرون_اوث_يرورس_يدينتيتي_سكوب_نوت_جرانتيد_خطأ": "apron_auth.errors.IdentityScopeNotGrantedError",
    "ابرون_اوث_يرورس_يدينتيتي_فيتش_خطأ": "apron_auth.errors.IdentityFetchError",
    "ابرون_اوث_يرورس_يدينتيتي_نوت_سوبورتيد_خطأ": "apron_auth.errors.IdentityNotSupportedError",
    "ابرون_اوث_يرورس_يسوير_فاليداتيون_خطأ": "apron_auth.errors.IssuerValidationError",
}

APRON_AUTH_CONSTS = {
    "ابرون_اوث_بروتوكولس_TYPE_تشيكينج": "apron_auth.protocols.TYPE_CHECKING",
    "ابرون_اوث_بروفيديرس_اتلاسيان_TYPE_تشيكينج": "apron_auth.providers.atlassian.TYPE_CHECKING",
    "ابرون_اوث_بروفيديرس_تيبيفورم_TYPE_تشيكينج": "apron_auth.providers.typeform.TYPE_CHECKING",
    "ابرون_اوث_بروفيديرس_ساليسفورك_TYPE_تشيكينج": "apron_auth.providers.salesforce.TYPE_CHECKING",
    "ابرون_اوث_بروفيديرس_لينير_TYPE_تشيكينج": "apron_auth.providers.linear.TYPE_CHECKING",
    "ابرون_اوث_بروفيديرس_ميكروسوفت_CLOCK_SKEW_ثوانٍ": "apron_auth.providers.microsoft.CLOCK_SKEW_SECONDS",
    "ابرون_اوث_بروفيديرس_ميكروسوفت_TYPE_تشيكينج": "apron_auth.providers.microsoft.TYPE_CHECKING",
    "ابرون_اوث_بروفيديرس_نوتيون_نوتيون_ريفوكاتيون_URL": "apron_auth.providers.notion.NOTION_REVOCATION_URL",
    "ابرون_اوث_بروفيديرس_ويدك_CLOCK_SKEW_ثوانٍ": "apron_auth.providers.oidc.CLOCK_SKEW_SECONDS",
    "ابرون_اوث_بروفيديرس_ويدك_TYPE_تشيكينج": "apron_auth.providers.oidc.TYPE_CHECKING",
    "ابرون_اوث_تيمبوراريلي_ونافيلابل": "apron_auth.TEMPORARILY_UNAVAILABLE",
    "ابرون_اوث_ستوريس_TYPE_تشيكينج": "apron_auth.stores.TYPE_CHECKING",
    "ابرون_اوث_ستوريس_افتراضي_MAX_AGE_ثوانٍ": "apron_auth.stores.DEFAULT_MAX_AGE_SECONDS",
    "ابرون_اوث_سكوبيس_TYPE_تشيكينج": "apron_auth.scopes.TYPE_CHECKING",
    "ابرون_اوث_سيرفير_ERROR": "apron_auth.SERVER_ERROR",
    "ابرون_اوث_كلينت_CLOCK_SKEW_ثوانٍ": "apron_auth.client.CLOCK_SKEW_SECONDS",
    "ابرون_اوث_كلينت_TYPE_تشيكينج": "apron_auth.client.TYPE_CHECKING",
    "ابرون_اوث_كلينت_تيمبوراريلي_ونافيلابل": "apron_auth.client.TEMPORARILY_UNAVAILABLE",
    "ابرون_اوث_كلينت_سيرفير_ERROR": "apron_auth.client.SERVER_ERROR",
    "ابرون_اوث_موديلس_ابليكاتيون_نوع_WEB": "apron_auth.models.ApplicationType.WEB",
    "ابرون_اوث_موديلس_ابليكاتيون_نوع_ناتيف": "apron_auth.models.ApplicationType.NATIVE",
    "ابرون_اوث_موديلس_افتراضي_MAX_AGE_ثوانٍ": "apron_auth.models.DEFAULT_MAX_AGE_SECONDS",
    "ابرون_اوث_موديلس_بروفيدير_SLACK": "apron_auth.models.Provider.SLACK",
    "ابرون_اوث_موديلس_بروفيدير_اتلاسيان": "apron_auth.models.Provider.ATLASSIAN",
    "ابرون_اوث_موديلس_بروفيدير_تيبيفورم": "apron_auth.models.Provider.TYPEFORM",
    "ابرون_اوث_موديلس_بروفيدير_جوجل": "apron_auth.models.Provider.GOOGLE",
    "ابرون_اوث_موديلس_بروفيدير_جيثوب": "apron_auth.models.Provider.GITHUB",
    "ابرون_اوث_موديلس_بروفيدير_ساليسفورك": "apron_auth.models.Provider.SALESFORCE",
    "ابرون_اوث_موديلس_بروفيدير_لينير": "apron_auth.models.Provider.LINEAR",
    "ابرون_اوث_موديلس_بروفيدير_ميكروسوفت": "apron_auth.models.Provider.MICROSOFT",
    "ابرون_اوث_موديلس_بروفيدير_نوتيون": "apron_auth.models.Provider.NOTION",
    "ابرون_اوث_موديلس_بروفيدير_هوبسبوت": "apron_auth.models.Provider.HUBSPOT",
    "ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود_NONE": "apron_auth.models.TokenEndpointAuthMethod.NONE",
    "ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود_كلينت_سيكريت_BASIC": "apron_auth.models.TokenEndpointAuthMethod.CLIENT_SECRET_BASIC",
    "ابرون_اوث_موديلس_توكين_يندبوينت_اوث_ميثود_كلينت_سيكريت_POST": "apron_auth.models.TokenEndpointAuthMethod.CLIENT_SECRET_POST",
    "ابرون_اوث_موديلس_ورل_فيلد_JWKS_URL": "apron_auth.models.UrlField.JWKS_URL",
    "ابرون_اوث_موديلس_ورل_فيلد_TOKEN_URL": "apron_auth.models.UrlField.TOKEN_URL",
    "ابرون_اوث_موديلس_ورل_فيلد_اوثوريز_URL": "apron_auth.models.UrlField.AUTHORIZE_URL",
    "ابرون_اوث_موديلس_ورل_فيلد_ريجيستراتيون_URL": "apron_auth.models.UrlField.REGISTRATION_URL",
    "ابرون_اوث_موديلس_ورل_فيلد_ريديريكت_URI": "apron_auth.models.UrlField.REDIRECT_URI",
    "ابرون_اوث_موديلس_ورل_فيلد_ريساورك": "apron_auth.models.UrlField.RESOURCE",
    "ابرون_اوث_موديلس_ورل_فيلد_ريفوكاتيون_URL": "apron_auth.models.UrlField.REVOCATION_URL",
    "ابرون_اوث_موديلس_ورل_فيلد_وسيرينفو_URL": "apron_auth.models.UrlField.USERINFO_URL",
    "ابرون_اوث_موديلس_ورل_فيلد_يسوير": "apron_auth.models.UrlField.ISSUER",
    "ابرون_اوث_وركلود_CLOCK_SKEW_ثوانٍ": "apron_auth.workload.CLOCK_SKEW_SECONDS",
    "ابرون_اوث_وركلود_TYPE_تشيكينج": "apron_auth.workload.TYPE_CHECKING",
    "ابرون_اوث_وناوثوريزيد_كلينت": "apron_auth.UNAUTHORIZED_CLIENT",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_اودينك": "apron_auth.errors.TokenValidationReason.AUDIENCE",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_سيجناتور": "apron_auth.errors.TokenValidationReason.SIGNATURE",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_كليمس": "apron_auth.errors.TokenValidationReason.CLAIMS",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_مالفورميد": "apron_auth.errors.TokenValidationReason.MALFORMED",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_منتهي": "apron_auth.errors.TokenValidationReason.EXPIRED",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_ونسوبورتيد": "apron_auth.errors.TokenValidationReason.UNSUPPORTED",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_ونكنون_KEY": "apron_auth.errors.TokenValidationReason.UNKNOWN_KEY",
    "ابرون_اوث_يرورس_توكين_فاليداتيون_ريسون_ونكنون_يسوير": "apron_auth.errors.TokenValidationReason.UNKNOWN_ISSUER",
    "ابرون_اوث_يرورس_تيمبوراريلي_ونافيلابل": "apron_auth.errors.TEMPORARILY_UNAVAILABLE",
    "ابرون_اوث_يرورس_سيرفير_ERROR": "apron_auth.errors.SERVER_ERROR",
    "ابرون_اوث_يرورس_فيلور_كيند_ريجيكتيد": "apron_auth.errors.FailureKind.REJECTED",
    "ابرون_اوث_يرورس_فيلور_كيند_ريفوسيد": "apron_auth.errors.FailureKind.REFUSED",
    "ابرون_اوث_يرورس_فيلور_كيند_سيرفير_ERROR": "apron_auth.errors.FailureKind.SERVER_ERROR",
    "ابرون_اوث_يرورس_فيلور_كيند_كونفيجوراتيون": "apron_auth.errors.FailureKind.CONFIGURATION",
    "ابرون_اوث_يرورس_فيلور_كيند_مهلة": "apron_auth.errors.FailureKind.TIMEOUT",
    "ابرون_اوث_يرورس_فيلور_كيند_ونريتشابل": "apron_auth.errors.FailureKind.UNREACHABLE",
    "ابرون_اوث_يرورس_فيلور_كيند_ونيكسبيكتيد": "apron_auth.errors.FailureKind.UNEXPECTED",
    "ابرون_اوث_يرورس_وناوثوريزيد_كلينت": "apron_auth.errors.UNAUTHORIZED_CLIENT",
    "ابرون_اوث_يرورس_ينفاليد_GRANT": "apron_auth.errors.INVALID_GRANT",
    "ابرون_اوث_يرورس_ينفاليد_كلينت": "apron_auth.errors.INVALID_CLIENT",
    "ابرون_اوث_ينفاليد_GRANT": "apron_auth.INVALID_GRANT",
    "ابرون_اوث_ينفاليد_كلينت": "apron_auth.INVALID_CLIENT",
}

IMPORT_MODULES = ['apron_auth', 'apron_auth.client', 'apron_auth.errors', 'apron_auth.mcp', 'apron_auth.models', 'apron_auth.pkce', 'apron_auth.protocols', 'apron_auth.providers.atlassian', 'apron_auth.providers.github', 'apron_auth.providers.google', 'apron_auth.providers.hubspot', 'apron_auth.providers.linear', 'apron_auth.providers.microsoft', 'apron_auth.providers.notion', 'apron_auth.providers.oidc', 'apron_auth.providers.salesforce', 'apron_auth.providers.slack', 'apron_auth.providers.typeform', 'apron_auth.scopes', 'apron_auth.stores', 'apron_auth.workload']
IMPORT_CHECK = r"(?<![\w.])(?:apron_auth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APRON_AUTH_HELP = [
    "# apron_auth - مكتبة apron_auth للغة APL",
]

_APRON_AUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apron_auth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APRON_AUTH_CONSTS:
        return APRON_AUTH_CONSTS[word]
    if word in APRON_AUTH_FUNCS:
        return APRON_AUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APRON_AUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APRON_AUTH_TOKEN.sub(_apron_auth_replace, text)
