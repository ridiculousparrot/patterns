class AppConfig:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AppConfig, cls).__new__(cls)
            cls._instance.app_name = "Notification System"
            cls._instance.environment = "dev"
        return cls._instance
