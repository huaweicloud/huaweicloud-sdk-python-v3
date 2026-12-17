# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateAdvancedAlarmConfigRequestBody:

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
        'enterprise_project_id': 'str',
        'name': 'str',
        'topic_urn': 'str',
        'is_notify_ddos': 'bool',
        'is_notify_blackhole': 'bool'
    }

    attribute_map = {
        'is_enabled': 'is_enabled',
        'enterprise_project_id': 'enterprise_project_id',
        'name': 'name',
        'topic_urn': 'topic_urn',
        'is_notify_ddos': 'is_notify_ddos',
        'is_notify_blackhole': 'is_notify_blackhole'
    }

    def __init__(self, is_enabled=None, enterprise_project_id=None, name=None, topic_urn=None, is_notify_ddos=None, is_notify_blackhole=None):
        r"""CreateAdvancedAlarmConfigRequestBody

        The model defined in huaweicloud sdk

        :param is_enabled: 是否开启，默认开启
        :type is_enabled: bool
        :param enterprise_project_id: 企业项目id
        :type enterprise_project_id: str
        :param name: 告警通知配置名称，只能由数字、字母、中划线、下划线和英文句点组成,且不能超过64个字符长度。
        :type name: str
        :param topic_urn: topic
        :type topic_urn: str
        :param is_notify_ddos: ddos攻击事件是否通知
        :type is_notify_ddos: bool
        :param is_notify_blackhole: 黑洞事件是否通知
        :type is_notify_blackhole: bool
        """
        
        

        self._is_enabled = None
        self._enterprise_project_id = None
        self._name = None
        self._topic_urn = None
        self._is_notify_ddos = None
        self._is_notify_blackhole = None
        self.discriminator = None

        if is_enabled is not None:
            self.is_enabled = is_enabled
        self.enterprise_project_id = enterprise_project_id
        self.name = name
        self.topic_urn = topic_urn
        self.is_notify_ddos = is_notify_ddos
        self.is_notify_blackhole = is_notify_blackhole

    @property
    def is_enabled(self):
        r"""Gets the is_enabled of this CreateAdvancedAlarmConfigRequestBody.

        是否开启，默认开启

        :return: The is_enabled of this CreateAdvancedAlarmConfigRequestBody.
        :rtype: bool
        """
        return self._is_enabled

    @is_enabled.setter
    def is_enabled(self, is_enabled):
        r"""Sets the is_enabled of this CreateAdvancedAlarmConfigRequestBody.

        是否开启，默认开启

        :param is_enabled: The is_enabled of this CreateAdvancedAlarmConfigRequestBody.
        :type is_enabled: bool
        """
        self._is_enabled = is_enabled

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this CreateAdvancedAlarmConfigRequestBody.

        企业项目id

        :return: The enterprise_project_id of this CreateAdvancedAlarmConfigRequestBody.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this CreateAdvancedAlarmConfigRequestBody.

        企业项目id

        :param enterprise_project_id: The enterprise_project_id of this CreateAdvancedAlarmConfigRequestBody.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def name(self):
        r"""Gets the name of this CreateAdvancedAlarmConfigRequestBody.

        告警通知配置名称，只能由数字、字母、中划线、下划线和英文句点组成,且不能超过64个字符长度。

        :return: The name of this CreateAdvancedAlarmConfigRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateAdvancedAlarmConfigRequestBody.

        告警通知配置名称，只能由数字、字母、中划线、下划线和英文句点组成,且不能超过64个字符长度。

        :param name: The name of this CreateAdvancedAlarmConfigRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def topic_urn(self):
        r"""Gets the topic_urn of this CreateAdvancedAlarmConfigRequestBody.

        topic

        :return: The topic_urn of this CreateAdvancedAlarmConfigRequestBody.
        :rtype: str
        """
        return self._topic_urn

    @topic_urn.setter
    def topic_urn(self, topic_urn):
        r"""Sets the topic_urn of this CreateAdvancedAlarmConfigRequestBody.

        topic

        :param topic_urn: The topic_urn of this CreateAdvancedAlarmConfigRequestBody.
        :type topic_urn: str
        """
        self._topic_urn = topic_urn

    @property
    def is_notify_ddos(self):
        r"""Gets the is_notify_ddos of this CreateAdvancedAlarmConfigRequestBody.

        ddos攻击事件是否通知

        :return: The is_notify_ddos of this CreateAdvancedAlarmConfigRequestBody.
        :rtype: bool
        """
        return self._is_notify_ddos

    @is_notify_ddos.setter
    def is_notify_ddos(self, is_notify_ddos):
        r"""Sets the is_notify_ddos of this CreateAdvancedAlarmConfigRequestBody.

        ddos攻击事件是否通知

        :param is_notify_ddos: The is_notify_ddos of this CreateAdvancedAlarmConfigRequestBody.
        :type is_notify_ddos: bool
        """
        self._is_notify_ddos = is_notify_ddos

    @property
    def is_notify_blackhole(self):
        r"""Gets the is_notify_blackhole of this CreateAdvancedAlarmConfigRequestBody.

        黑洞事件是否通知

        :return: The is_notify_blackhole of this CreateAdvancedAlarmConfigRequestBody.
        :rtype: bool
        """
        return self._is_notify_blackhole

    @is_notify_blackhole.setter
    def is_notify_blackhole(self, is_notify_blackhole):
        r"""Sets the is_notify_blackhole of this CreateAdvancedAlarmConfigRequestBody.

        黑洞事件是否通知

        :param is_notify_blackhole: The is_notify_blackhole of this CreateAdvancedAlarmConfigRequestBody.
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
        if not isinstance(other, CreateAdvancedAlarmConfigRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
