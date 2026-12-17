# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class AlarmConfigItem:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'alarm_id': 'str',
        'name': 'str',
        'is_enabled': 'bool',
        'topic_urn': 'str',
        'enterprise_project_id': 'str',
        'update_time': 'int',
        'is_notify_ddos': 'bool',
        'is_notify_blackhole': 'bool'
    }

    attribute_map = {
        'alarm_id': 'alarm_id',
        'name': 'name',
        'is_enabled': 'is_enabled',
        'topic_urn': 'topic_urn',
        'enterprise_project_id': 'enterprise_project_id',
        'update_time': 'update_time',
        'is_notify_ddos': 'is_notify_ddos',
        'is_notify_blackhole': 'is_notify_blackhole'
    }

    def __init__(self, alarm_id=None, name=None, is_enabled=None, topic_urn=None, enterprise_project_id=None, update_time=None, is_notify_ddos=None, is_notify_blackhole=None):
        r"""AlarmConfigItem

        The model defined in huaweicloud sdk

        :param alarm_id: id
        :type alarm_id: str
        :param name: 告警通知配置名称
        :type name: str
        :param is_enabled: 告警通知配置是否开启
        :type is_enabled: bool
        :param topic_urn: topic
        :type topic_urn: str
        :param enterprise_project_id: 企业项目id
        :type enterprise_project_id: str
        :param update_time: 更新时间，13位毫秒级时间戳
        :type update_time: int
        :param is_notify_ddos: ddos攻击事件是否通知
        :type is_notify_ddos: bool
        :param is_notify_blackhole: 黑洞事件是否通知
        :type is_notify_blackhole: bool
        """
        
        

        self._alarm_id = None
        self._name = None
        self._is_enabled = None
        self._topic_urn = None
        self._enterprise_project_id = None
        self._update_time = None
        self._is_notify_ddos = None
        self._is_notify_blackhole = None
        self.discriminator = None

        self.alarm_id = alarm_id
        self.name = name
        self.is_enabled = is_enabled
        self.topic_urn = topic_urn
        self.enterprise_project_id = enterprise_project_id
        self.update_time = update_time
        self.is_notify_ddos = is_notify_ddos
        self.is_notify_blackhole = is_notify_blackhole

    @property
    def alarm_id(self):
        r"""Gets the alarm_id of this AlarmConfigItem.

        id

        :return: The alarm_id of this AlarmConfigItem.
        :rtype: str
        """
        return self._alarm_id

    @alarm_id.setter
    def alarm_id(self, alarm_id):
        r"""Sets the alarm_id of this AlarmConfigItem.

        id

        :param alarm_id: The alarm_id of this AlarmConfigItem.
        :type alarm_id: str
        """
        self._alarm_id = alarm_id

    @property
    def name(self):
        r"""Gets the name of this AlarmConfigItem.

        告警通知配置名称

        :return: The name of this AlarmConfigItem.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this AlarmConfigItem.

        告警通知配置名称

        :param name: The name of this AlarmConfigItem.
        :type name: str
        """
        self._name = name

    @property
    def is_enabled(self):
        r"""Gets the is_enabled of this AlarmConfigItem.

        告警通知配置是否开启

        :return: The is_enabled of this AlarmConfigItem.
        :rtype: bool
        """
        return self._is_enabled

    @is_enabled.setter
    def is_enabled(self, is_enabled):
        r"""Sets the is_enabled of this AlarmConfigItem.

        告警通知配置是否开启

        :param is_enabled: The is_enabled of this AlarmConfigItem.
        :type is_enabled: bool
        """
        self._is_enabled = is_enabled

    @property
    def topic_urn(self):
        r"""Gets the topic_urn of this AlarmConfigItem.

        topic

        :return: The topic_urn of this AlarmConfigItem.
        :rtype: str
        """
        return self._topic_urn

    @topic_urn.setter
    def topic_urn(self, topic_urn):
        r"""Sets the topic_urn of this AlarmConfigItem.

        topic

        :param topic_urn: The topic_urn of this AlarmConfigItem.
        :type topic_urn: str
        """
        self._topic_urn = topic_urn

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this AlarmConfigItem.

        企业项目id

        :return: The enterprise_project_id of this AlarmConfigItem.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this AlarmConfigItem.

        企业项目id

        :param enterprise_project_id: The enterprise_project_id of this AlarmConfigItem.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def update_time(self):
        r"""Gets the update_time of this AlarmConfigItem.

        更新时间，13位毫秒级时间戳

        :return: The update_time of this AlarmConfigItem.
        :rtype: int
        """
        return self._update_time

    @update_time.setter
    def update_time(self, update_time):
        r"""Sets the update_time of this AlarmConfigItem.

        更新时间，13位毫秒级时间戳

        :param update_time: The update_time of this AlarmConfigItem.
        :type update_time: int
        """
        self._update_time = update_time

    @property
    def is_notify_ddos(self):
        r"""Gets the is_notify_ddos of this AlarmConfigItem.

        ddos攻击事件是否通知

        :return: The is_notify_ddos of this AlarmConfigItem.
        :rtype: bool
        """
        return self._is_notify_ddos

    @is_notify_ddos.setter
    def is_notify_ddos(self, is_notify_ddos):
        r"""Sets the is_notify_ddos of this AlarmConfigItem.

        ddos攻击事件是否通知

        :param is_notify_ddos: The is_notify_ddos of this AlarmConfigItem.
        :type is_notify_ddos: bool
        """
        self._is_notify_ddos = is_notify_ddos

    @property
    def is_notify_blackhole(self):
        r"""Gets the is_notify_blackhole of this AlarmConfigItem.

        黑洞事件是否通知

        :return: The is_notify_blackhole of this AlarmConfigItem.
        :rtype: bool
        """
        return self._is_notify_blackhole

    @is_notify_blackhole.setter
    def is_notify_blackhole(self, is_notify_blackhole):
        r"""Sets the is_notify_blackhole of this AlarmConfigItem.

        黑洞事件是否通知

        :param is_notify_blackhole: The is_notify_blackhole of this AlarmConfigItem.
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
        if not isinstance(other, AlarmConfigItem):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
