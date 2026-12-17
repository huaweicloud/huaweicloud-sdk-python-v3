# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SetConfigurationRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'default_backup_method': 'str',
        'enable_standby_backup': 'bool'
    }

    attribute_map = {
        'default_backup_method': 'default_backup_method',
        'enable_standby_backup': 'enable_standby_backup'
    }

    def __init__(self, default_backup_method=None, enable_standby_backup=None):
        r"""SetConfigurationRequestBody

        The model defined in huaweicloud sdk

        :param default_backup_method: 备份方式 - EBACKUP - PHYSICALBACKUP
        :type default_backup_method: str
        :param enable_standby_backup: 是否启用备机备份 - true：启用备机备份。 - false：不启用备机备份。
        :type enable_standby_backup: bool
        """
        
        

        self._default_backup_method = None
        self._enable_standby_backup = None
        self.discriminator = None

        if default_backup_method is not None:
            self.default_backup_method = default_backup_method
        if enable_standby_backup is not None:
            self.enable_standby_backup = enable_standby_backup

    @property
    def default_backup_method(self):
        r"""Gets the default_backup_method of this SetConfigurationRequestBody.

        备份方式 - EBACKUP - PHYSICALBACKUP

        :return: The default_backup_method of this SetConfigurationRequestBody.
        :rtype: str
        """
        return self._default_backup_method

    @default_backup_method.setter
    def default_backup_method(self, default_backup_method):
        r"""Sets the default_backup_method of this SetConfigurationRequestBody.

        备份方式 - EBACKUP - PHYSICALBACKUP

        :param default_backup_method: The default_backup_method of this SetConfigurationRequestBody.
        :type default_backup_method: str
        """
        self._default_backup_method = default_backup_method

    @property
    def enable_standby_backup(self):
        r"""Gets the enable_standby_backup of this SetConfigurationRequestBody.

        是否启用备机备份 - true：启用备机备份。 - false：不启用备机备份。

        :return: The enable_standby_backup of this SetConfigurationRequestBody.
        :rtype: bool
        """
        return self._enable_standby_backup

    @enable_standby_backup.setter
    def enable_standby_backup(self, enable_standby_backup):
        r"""Sets the enable_standby_backup of this SetConfigurationRequestBody.

        是否启用备机备份 - true：启用备机备份。 - false：不启用备机备份。

        :param enable_standby_backup: The enable_standby_backup of this SetConfigurationRequestBody.
        :type enable_standby_backup: bool
        """
        self._enable_standby_backup = enable_standby_backup

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, SetConfigurationRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
