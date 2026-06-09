from abc import ABC, abstractmethod


class EmailProvider(ABC):
    @abstractmethod
    def connect(self):
        pass


class SMSProvider(ABC):
    @abstractmethod
    def connect(self):
        pass


class DevEmailProvider(EmailProvider):
    def connect(self):
        print("Conectando ao provedor de EMAIL de desenvolvimento")


class DevSMSProvider(SMSProvider):
    def connect(self):
        print("Conectando ao provedor de SMS de desenvolvimento")


class ProdEmailProvider(EmailProvider):
    def connect(self):
        print("Conectando ao provedor de EMAIL de produção")


class ProdSMSProvider(SMSProvider):
    def connect(self):
        print("Conectando ao provedor de SMS de produção")


class ProviderFactory(ABC):
    @abstractmethod
    def create_email_provider(self) -> EmailProvider:
        pass

    @abstractmethod
    def create_sms_provider(self) -> SMSProvider:
        pass


class DevProviderFactory(ProviderFactory):
    def create_email_provider(self):
        return DevEmailProvider()

    def create_sms_provider(self):
        return DevSMSProvider()


class ProdProviderFactory(ProviderFactory):
    def create_email_provider(self):
        return ProdEmailProvider()

    def create_sms_provider(self):
        return ProdSMSProvider()
