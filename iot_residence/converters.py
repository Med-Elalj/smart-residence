class DeviceConverter:
    regex = 'led|fan|window'

    def to_python(self, value):
        return value

    def to_url(self, value):
        return value