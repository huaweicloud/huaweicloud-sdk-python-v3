# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SupabaseHaConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'mode': 'str',
        'replication_mode': 'str'
    }

    attribute_map = {
        'mode': 'mode',
        'replication_mode': 'replication_mode'
    }

    def __init__(self, mode=None, replication_mode=None):
        r"""SupabaseHaConfig

        The model defined in huaweicloud sdk

        :param mode: PG实例部署模式。主备应用建议新建Ha模式实例。
        :type mode: str
        :param replication_mode: 主备复制模式。
        :type replication_mode: str
        """
        
        

        self._mode = None
        self._replication_mode = None
        self.discriminator = None

        self.mode = mode
        if replication_mode is not None:
            self.replication_mode = replication_mode

    @property
    def mode(self):
        r"""Gets the mode of this SupabaseHaConfig.

        PG实例部署模式。主备应用建议新建Ha模式实例。

        :return: The mode of this SupabaseHaConfig.
        :rtype: str
        """
        return self._mode

    @mode.setter
    def mode(self, mode):
        r"""Sets the mode of this SupabaseHaConfig.

        PG实例部署模式。主备应用建议新建Ha模式实例。

        :param mode: The mode of this SupabaseHaConfig.
        :type mode: str
        """
        self._mode = mode

    @property
    def replication_mode(self):
        r"""Gets the replication_mode of this SupabaseHaConfig.

        主备复制模式。

        :return: The replication_mode of this SupabaseHaConfig.
        :rtype: str
        """
        return self._replication_mode

    @replication_mode.setter
    def replication_mode(self, replication_mode):
        r"""Sets the replication_mode of this SupabaseHaConfig.

        主备复制模式。

        :param replication_mode: The replication_mode of this SupabaseHaConfig.
        :type replication_mode: str
        """
        self._replication_mode = replication_mode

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
        if not isinstance(other, SupabaseHaConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
