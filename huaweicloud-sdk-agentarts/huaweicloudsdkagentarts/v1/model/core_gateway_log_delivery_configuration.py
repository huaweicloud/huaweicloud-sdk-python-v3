# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreGatewayLogDeliveryConfiguration:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'enabled': 'bool',
        'log_group_id': 'str',
        'log_stream_id': 'str'
    }

    attribute_map = {
        'enabled': 'enabled',
        'log_group_id': 'log_group_id',
        'log_stream_id': 'log_stream_id'
    }

    def __init__(self, enabled=None, log_group_id=None, log_stream_id=None):
        r"""CoreGatewayLogDeliveryConfiguration

        The model defined in huaweicloud sdk

        :param enabled: **参数解释：** 是否启用日志。 **取值范围：** 当取值为true时，表示启用日志。当取值为false时，表示不启用日志。 
        :type enabled: bool
        :param log_group_id: **参数解释：** LTS日志组ID，云日志服务的日志组唯一标识。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 
        :type log_group_id: str
        :param log_stream_id: **参数解释：** LTS日志流ID，云日志服务的日志流唯一标识。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 
        :type log_stream_id: str
        """
        
        

        self._enabled = None
        self._log_group_id = None
        self._log_stream_id = None
        self.discriminator = None

        self.enabled = enabled
        if log_group_id is not None:
            self.log_group_id = log_group_id
        if log_stream_id is not None:
            self.log_stream_id = log_stream_id

    @property
    def enabled(self):
        r"""Gets the enabled of this CoreGatewayLogDeliveryConfiguration.

        **参数解释：** 是否启用日志。 **取值范围：** 当取值为true时，表示启用日志。当取值为false时，表示不启用日志。 

        :return: The enabled of this CoreGatewayLogDeliveryConfiguration.
        :rtype: bool
        """
        return self._enabled

    @enabled.setter
    def enabled(self, enabled):
        r"""Sets the enabled of this CoreGatewayLogDeliveryConfiguration.

        **参数解释：** 是否启用日志。 **取值范围：** 当取值为true时，表示启用日志。当取值为false时，表示不启用日志。 

        :param enabled: The enabled of this CoreGatewayLogDeliveryConfiguration.
        :type enabled: bool
        """
        self._enabled = enabled

    @property
    def log_group_id(self):
        r"""Gets the log_group_id of this CoreGatewayLogDeliveryConfiguration.

        **参数解释：** LTS日志组ID，云日志服务的日志组唯一标识。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :return: The log_group_id of this CoreGatewayLogDeliveryConfiguration.
        :rtype: str
        """
        return self._log_group_id

    @log_group_id.setter
    def log_group_id(self, log_group_id):
        r"""Sets the log_group_id of this CoreGatewayLogDeliveryConfiguration.

        **参数解释：** LTS日志组ID，云日志服务的日志组唯一标识。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :param log_group_id: The log_group_id of this CoreGatewayLogDeliveryConfiguration.
        :type log_group_id: str
        """
        self._log_group_id = log_group_id

    @property
    def log_stream_id(self):
        r"""Gets the log_stream_id of this CoreGatewayLogDeliveryConfiguration.

        **参数解释：** LTS日志流ID，云日志服务的日志流唯一标识。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :return: The log_stream_id of this CoreGatewayLogDeliveryConfiguration.
        :rtype: str
        """
        return self._log_stream_id

    @log_stream_id.setter
    def log_stream_id(self, log_stream_id):
        r"""Sets the log_stream_id of this CoreGatewayLogDeliveryConfiguration.

        **参数解释：** LTS日志流ID，云日志服务的日志流唯一标识。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。 

        :param log_stream_id: The log_stream_id of this CoreGatewayLogDeliveryConfiguration.
        :type log_stream_id: str
        """
        self._log_stream_id = log_stream_id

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
        if not isinstance(other, CoreGatewayLogDeliveryConfiguration):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
