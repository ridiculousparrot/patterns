from config import AppConfig
from notifications import NotificationFactory
from providers import DevProviderFactory, ProdProviderFactory

config = AppConfig()

print(config.app_name)
print(config.environment)

if config.environment == "dev":
    provider_factory = DevProviderFactory()
else:
    provider_factory = ProdProviderFactory()

email_provider = provider_factory.create_email_provider()
sms_provider = provider_factory.create_sms_provider()

email_provider.connect()
sms_provider.connect()

email = NotificationFactory.create_notification("email")
sms = NotificationFactory.create_notification("sms")
push = NotificationFactory.create_notification("push")

email.send("Bem-vindo ao sistema!")
sms.send("Seu código é 1234")
push.send("Você recebeu uma nova mensagem")
