# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreAgentRequestBodyLifecycleConfig:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'idle_session_timeout_sec': 'int',
        'max_alive_time_sec': 'int'
    }

    attribute_map = {
        'idle_session_timeout_sec': 'idle_session_timeout_sec',
        'max_alive_time_sec': 'max_alive_time_sec'
    }

    def __init__(self, idle_session_timeout_sec=None, max_alive_time_sec=None):
        r"""UpdateCoreAgentRequestBodyLifecycleConfig

        The model defined in huaweicloud sdk

        :param idle_session_timeout_sec: **参数解释**： 空闲会话超时（秒）。 **约束限制**： 不涉及。 **取值范围**： null或[60,604800]（含边界，604800秒&#x3D;7天）。 **默认取值**： 900秒（15分钟）。
        :type idle_session_timeout_sec: int
        :param max_alive_time_sec: **参数解释**： 最大存活时间（秒）。 **约束限制**： 不涉及。 **取值范围**： null或[60,604800]（含边界，604800秒&#x3D;7天）。 **默认取值**： 86400秒（24小时）。
        :type max_alive_time_sec: int
        """
        
        

        self._idle_session_timeout_sec = None
        self._max_alive_time_sec = None
        self.discriminator = None

        if idle_session_timeout_sec is not None:
            self.idle_session_timeout_sec = idle_session_timeout_sec
        if max_alive_time_sec is not None:
            self.max_alive_time_sec = max_alive_time_sec

    @property
    def idle_session_timeout_sec(self):
        r"""Gets the idle_session_timeout_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.

        **参数解释**： 空闲会话超时（秒）。 **约束限制**： 不涉及。 **取值范围**： null或[60,604800]（含边界，604800秒=7天）。 **默认取值**： 900秒（15分钟）。

        :return: The idle_session_timeout_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.
        :rtype: int
        """
        return self._idle_session_timeout_sec

    @idle_session_timeout_sec.setter
    def idle_session_timeout_sec(self, idle_session_timeout_sec):
        r"""Sets the idle_session_timeout_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.

        **参数解释**： 空闲会话超时（秒）。 **约束限制**： 不涉及。 **取值范围**： null或[60,604800]（含边界，604800秒=7天）。 **默认取值**： 900秒（15分钟）。

        :param idle_session_timeout_sec: The idle_session_timeout_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.
        :type idle_session_timeout_sec: int
        """
        self._idle_session_timeout_sec = idle_session_timeout_sec

    @property
    def max_alive_time_sec(self):
        r"""Gets the max_alive_time_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.

        **参数解释**： 最大存活时间（秒）。 **约束限制**： 不涉及。 **取值范围**： null或[60,604800]（含边界，604800秒=7天）。 **默认取值**： 86400秒（24小时）。

        :return: The max_alive_time_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.
        :rtype: int
        """
        return self._max_alive_time_sec

    @max_alive_time_sec.setter
    def max_alive_time_sec(self, max_alive_time_sec):
        r"""Sets the max_alive_time_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.

        **参数解释**： 最大存活时间（秒）。 **约束限制**： 不涉及。 **取值范围**： null或[60,604800]（含边界，604800秒=7天）。 **默认取值**： 86400秒（24小时）。

        :param max_alive_time_sec: The max_alive_time_sec of this UpdateCoreAgentRequestBodyLifecycleConfig.
        :type max_alive_time_sec: int
        """
        self._max_alive_time_sec = max_alive_time_sec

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
        if not isinstance(other, UpdateCoreAgentRequestBodyLifecycleConfig):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
