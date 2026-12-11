class ConfigError(Exception):
    """
    Exception personnalisée levée lors d'une erreur liée au fichier de
    configuration.
    """
    def __init__(self, msg: str):
        """
        Initialise l'erreur avec un message explicatif.

        Args:
            msg (str): Le message décrivant la cause de l'erreur.
        """
        super().__init__(f'Configuration Error: {msg}')
        self.msg = msg
