# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateAdvancedAlarmConfigRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'is_enabled': 'bool',
        'name': 'str',
        'topic_urn': 'str',
        'is_notify_ddos': 'bool',
        'is_notify_blackhole': 'bool'
    }

    attribute_map = {
        'is_enabled': 'is_enabled',
        'name': 'name',
        'topic_urn': 'topic_urn',
        'is_notify_ddos': 'is_notify_ddos',
        'is_notify_blackhole': 'is_notify_blackhole'
    }

    def __init__(self, is_enabled=None, name=None, topic_urn=None, is_notify_ddos=None, is_notify_blackhole=None):
        r"""UpdateAdvancedAlarmConfigRequestBody

        The model defined in huaweicloud sdk

        :param is_enabled: 告警通知配置是否开启
        :type is_enabled: bool
        :param name: 告警通知配置名称
        :type name: str
        :param topic_urn: topic
        :type topic_urn: str
        :param is_notify_ddos: ddos攻击事件是否通知
        :type is_notify_ddos: bool
        :param is_notify_blackhole: 黑洞事件是否通知
        :type is_notify_blackhole: bool
        """
        
        

        self._is_enabled = None
        self._name = None
        self._topic_urn = None
        self._is_notify_ddos = None
        self._is_notify_blackhole = None
        self.discriminator = None

        if is_enabled is not None:
            self.is_enabled = is_enabled
        if name is not None:
            self.name = name
        if topic_urn is not None:
            self.topic_urn = topic_urn
        if is_notify_ddos is not None:
            self.is_notify_ddos = is_notify_ddos
        if is_notify_blackhole is not None:
            self.is_notify_blackhole = is_notify_blackhole

    @property
    def is_enabled(self):
        r"""Gets the is_enabled of this UpdateAdvancedAlarmConfigRequestBody.

        告警通知配置是否开启

        :return: The is_enabled of this UpdateAdvancedAlarmConfigRequestBody.
        :rtype: bool
        """
        return self._is_enabled

    @is_enabled.setter
    def is_enabled(self, is_enabled):
        r"""Sets the is_enabled of this UpdateAdvancedAlarmConfigRequestBody.

        告警通知配置是否开启

        :param is_enabled: The is_enabled of this UpdateAdvancedAlarmConfigRequestBody.
        :type is_enabled: bool
        """
        self._is_enabled = is_enabled

    @property
    def name(self):
        r"""Gets the name of this UpdateAdvancedAlarmConfigRequestBody.

        告警通知配置名称

        :return: The name of this UpdateAdvancedAlarmConfigRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateAdvancedAlarmConfigRequestBody.

        告警通知配置名称

        :param name: The name of this UpdateAdvancedAlarmConfigRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def topic_urn(self):
        r"""Gets the topic_urn of this UpdateAdvancedAlarmConfigRequestBody.

        topic

        :return: The topic_urn of this UpdateAdvancedAlarmConfigRequestBody.
        :rtype: str
        """
        return self._topic_urn

    @topic_urn.setter
    def topic_urn(self, topic_urn):
        r"""Sets the topic_urn of this UpdateAdvancedAlarmConfigRequestBody.

        topic

        :param topic_urn: The topic_urn of this UpdateAdvancedAlarmConfigRequestBody.
        :type topic_urn: str
        """
        self._topic_urn = topic_urn

    @property
    def is_notify_ddos(self):
        r"""Gets the is_notify_ddos of this UpdateAdvancedAlarmConfigRequestBody.

        ddos攻击事件是否通知

        :return: The is_notify_ddos of this UpdateAdvancedAlarmConfigRequestBody.
        :rtype: bool
        """
        return self._is_notify_ddos

    @is_notify_ddos.setter
    def is_notify_ddos(self, is_notify_ddos):
        r"""Sets the is_notify_ddos of this UpdateAdvancedAlarmConfigRequestBody.

        ddos攻击事件是否通知

        :param is_notify_ddos: The is_notify_ddos of this UpdateAdvancedAlarmConfigRequestBody.
        :type is_notify_ddos: bool
        """
        self._is_notify_ddos = is_notify_ddos

    @property
    def is_notify_blackhole(self):
        r"""Gets the is_notify_blackhole of this UpdateAdvancedAlarmConfigRequestBody.

        黑洞事件是否通知

        :return: The is_notify_blackhole of this UpdateAdvancedAlarmConfigRequestBody.
        :rtype: bool
        """
        return self._is_notify_blackhole

    @is_notify_blackhole.setter
    def is_notify_blackhole(self, is_notify_blackhole):
        r"""Sets the is_notify_blackhole of this UpdateAdvancedAlarmConfigRequestBody.

        黑洞事件是否通知

        :param is_notify_blackhole: The is_notify_blackhole of this UpdateAdvancedAlarmConfigRequestBody.
        :type is_notify_blackhole: bool
        """
        self._is_notify_blackhole = is_notify_blackhole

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
        if not isinstance(other, UpdateAdvancedAlarmConfigRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
