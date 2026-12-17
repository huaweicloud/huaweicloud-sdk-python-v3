# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCnadAdvancedAlarmConfigResponse(SdkResponse):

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
        r"""UpdateCnadAdvancedAlarmConfigResponse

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
        
        super().__init__()

        self._alarm_id = None
        self._name = None
        self._is_enabled = None
        self._topic_urn = None
        self._enterprise_project_id = None
        self._update_time = None
        self._is_notify_ddos = None
        self._is_notify_blackhole = None
        self.discriminator = None

        if alarm_id is not None:
            self.alarm_id = alarm_id
        if name is not None:
            self.name = name
        if is_enabled is not None:
            self.is_enabled = is_enabled
        if topic_urn is not None:
            self.topic_urn = topic_urn
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if update_time is not None:
            self.update_time = update_time
        if is_notify_ddos is not None:
            self.is_notify_ddos = is_notify_ddos
        if is_notify_blackhole is not None:
            self.is_notify_blackhole = is_notify_blackhole

    @property
    def alarm_id(self):
        r"""Gets the alarm_id of this UpdateCnadAdvancedAlarmConfigResponse.

        id

        :return: The alarm_id of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: str
        """
        return self._alarm_id

    @alarm_id.setter
    def alarm_id(self, alarm_id):
        r"""Sets the alarm_id of this UpdateCnadAdvancedAlarmConfigResponse.

        id

        :param alarm_id: The alarm_id of this UpdateCnadAdvancedAlarmConfigResponse.
        :type alarm_id: str
        """
        self._alarm_id = alarm_id

    @property
    def name(self):
        r"""Gets the name of this UpdateCnadAdvancedAlarmConfigResponse.

        告警通知配置名称

        :return: The name of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateCnadAdvancedAlarmConfigResponse.

        告警通知配置名称

        :param name: The name of this UpdateCnadAdvancedAlarmConfigResponse.
        :type name: str
        """
        self._name = name

    @property
    def is_enabled(self):
        r"""Gets the is_enabled of this UpdateCnadAdvancedAlarmConfigResponse.

        告警通知配置是否开启

        :return: The is_enabled of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: bool
        """
        return self._is_enabled

    @is_enabled.setter
    def is_enabled(self, is_enabled):
        r"""Sets the is_enabled of this UpdateCnadAdvancedAlarmConfigResponse.

        告警通知配置是否开启

        :param is_enabled: The is_enabled of this UpdateCnadAdvancedAlarmConfigResponse.
        :type is_enabled: bool
        """
        self._is_enabled = is_enabled

    @property
    def topic_urn(self):
        r"""Gets the topic_urn of this UpdateCnadAdvancedAlarmConfigResponse.

        topic

        :return: The topic_urn of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: str
        """
        return self._topic_urn

    @topic_urn.setter
    def topic_urn(self, topic_urn):
        r"""Sets the topic_urn of this UpdateCnadAdvancedAlarmConfigResponse.

        topic

        :param topic_urn: The topic_urn of this UpdateCnadAdvancedAlarmConfigResponse.
        :type topic_urn: str
        """
        self._topic_urn = topic_urn

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this UpdateCnadAdvancedAlarmConfigResponse.

        企业项目id

        :return: The enterprise_project_id of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this UpdateCnadAdvancedAlarmConfigResponse.

        企业项目id

        :param enterprise_project_id: The enterprise_project_id of this UpdateCnadAdvancedAlarmConfigResponse.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def update_time(self):
        r"""Gets the update_time of this UpdateCnadAdvancedAlarmConfigResponse.

        更新时间，13位毫秒级时间戳

        :return: The update_time of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: int
        """
        return self._update_time

    @update_time.setter
    def update_time(self, update_time):
        r"""Sets the update_time of this UpdateCnadAdvancedAlarmConfigResponse.

        更新时间，13位毫秒级时间戳

        :param update_time: The update_time of this UpdateCnadAdvancedAlarmConfigResponse.
        :type update_time: int
        """
        self._update_time = update_time

    @property
    def is_notify_ddos(self):
        r"""Gets the is_notify_ddos of this UpdateCnadAdvancedAlarmConfigResponse.

        ddos攻击事件是否通知

        :return: The is_notify_ddos of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: bool
        """
        return self._is_notify_ddos

    @is_notify_ddos.setter
    def is_notify_ddos(self, is_notify_ddos):
        r"""Sets the is_notify_ddos of this UpdateCnadAdvancedAlarmConfigResponse.

        ddos攻击事件是否通知

        :param is_notify_ddos: The is_notify_ddos of this UpdateCnadAdvancedAlarmConfigResponse.
        :type is_notify_ddos: bool
        """
        self._is_notify_ddos = is_notify_ddos

    @property
    def is_notify_blackhole(self):
        r"""Gets the is_notify_blackhole of this UpdateCnadAdvancedAlarmConfigResponse.

        黑洞事件是否通知

        :return: The is_notify_blackhole of this UpdateCnadAdvancedAlarmConfigResponse.
        :rtype: bool
        """
        return self._is_notify_blackhole

    @is_notify_blackhole.setter
    def is_notify_blackhole(self, is_notify_blackhole):
        r"""Sets the is_notify_blackhole of this UpdateCnadAdvancedAlarmConfigResponse.

        黑洞事件是否通知

        :param is_notify_blackhole: The is_notify_blackhole of this UpdateCnadAdvancedAlarmConfigResponse.
        :type is_notify_blackhole: bool
        """
        self._is_notify_blackhole = is_notify_blackhole

    def to_dict(self):
        import warnings
        warnings.warn("UpdateCnadAdvancedAlarmConfigResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, UpdateCnadAdvancedAlarmConfigResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
