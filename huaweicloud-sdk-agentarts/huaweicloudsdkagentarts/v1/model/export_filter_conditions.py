# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ExportFilterConditions:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'actor_id': 'str',
        'session_id': 'str',
        'strategy_type': 'str',
        'start_time': 'int',
        'end_time': 'int'
    }

    attribute_map = {
        'actor_id': 'actor_id',
        'session_id': 'session_id',
        'strategy_type': 'strategy_type',
        'start_time': 'start_time',
        'end_time': 'end_time'
    }

    def __init__(self, actor_id=None, session_id=None, strategy_type=None, start_time=None, end_time=None):
        r"""ExportFilterConditions

        The model defined in huaweicloud sdk

        :param actor_id: **参数解释：** 按用户 ID（Actor ID）过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** 长度 1-64  **默认取值：** 不涉及。 
        :type actor_id: str
        :param session_id: **参数解释：** 按会话 ID（Session ID）过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** 长度 1-64 字符。 **默认取值：** 不涉及。 
        :type session_id: str
        :param strategy_type: **参数解释：** 按策略类型过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** - semantic: 语义记忆 - summary: 摘要记忆 - user_preference: 用户偏好 - episodic: 情景记忆 - event: 事件记忆 - custom: 自定义 - procedural: 过程记忆 **默认取值：** 不涉及。 
        :type strategy_type: str
        :param start_time: **参数解释：** 起始时间戳（毫秒），按记忆创建时间过滤。 **约束限制：** 不涉及。 **取值范围：** 0-9223372036854775807。 **默认取值：** 不涉及。 
        :type start_time: int
        :param end_time: **参数解释：** 结束时间戳（毫秒），按记忆创建时间过滤。 **约束限制：** 不涉及。 **取值范围：** 0-9223372036854775807。 **默认取值：** 不涉及。 
        :type end_time: int
        """
        
        

        self._actor_id = None
        self._session_id = None
        self._strategy_type = None
        self._start_time = None
        self._end_time = None
        self.discriminator = None

        if actor_id is not None:
            self.actor_id = actor_id
        if session_id is not None:
            self.session_id = session_id
        if strategy_type is not None:
            self.strategy_type = strategy_type
        if start_time is not None:
            self.start_time = start_time
        if end_time is not None:
            self.end_time = end_time

    @property
    def actor_id(self):
        r"""Gets the actor_id of this ExportFilterConditions.

        **参数解释：** 按用户 ID（Actor ID）过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** 长度 1-64  **默认取值：** 不涉及。 

        :return: The actor_id of this ExportFilterConditions.
        :rtype: str
        """
        return self._actor_id

    @actor_id.setter
    def actor_id(self, actor_id):
        r"""Sets the actor_id of this ExportFilterConditions.

        **参数解释：** 按用户 ID（Actor ID）过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** 长度 1-64  **默认取值：** 不涉及。 

        :param actor_id: The actor_id of this ExportFilterConditions.
        :type actor_id: str
        """
        self._actor_id = actor_id

    @property
    def session_id(self):
        r"""Gets the session_id of this ExportFilterConditions.

        **参数解释：** 按会话 ID（Session ID）过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** 长度 1-64 字符。 **默认取值：** 不涉及。 

        :return: The session_id of this ExportFilterConditions.
        :rtype: str
        """
        return self._session_id

    @session_id.setter
    def session_id(self, session_id):
        r"""Sets the session_id of this ExportFilterConditions.

        **参数解释：** 按会话 ID（Session ID）过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** 长度 1-64 字符。 **默认取值：** 不涉及。 

        :param session_id: The session_id of this ExportFilterConditions.
        :type session_id: str
        """
        self._session_id = session_id

    @property
    def strategy_type(self):
        r"""Gets the strategy_type of this ExportFilterConditions.

        **参数解释：** 按策略类型过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** - semantic: 语义记忆 - summary: 摘要记忆 - user_preference: 用户偏好 - episodic: 情景记忆 - event: 事件记忆 - custom: 自定义 - procedural: 过程记忆 **默认取值：** 不涉及。 

        :return: The strategy_type of this ExportFilterConditions.
        :rtype: str
        """
        return self._strategy_type

    @strategy_type.setter
    def strategy_type(self, strategy_type):
        r"""Sets the strategy_type of this ExportFilterConditions.

        **参数解释：** 按策略类型过滤导出记忆。 **约束限制：** 不涉及。 **取值范围：** - semantic: 语义记忆 - summary: 摘要记忆 - user_preference: 用户偏好 - episodic: 情景记忆 - event: 事件记忆 - custom: 自定义 - procedural: 过程记忆 **默认取值：** 不涉及。 

        :param strategy_type: The strategy_type of this ExportFilterConditions.
        :type strategy_type: str
        """
        self._strategy_type = strategy_type

    @property
    def start_time(self):
        r"""Gets the start_time of this ExportFilterConditions.

        **参数解释：** 起始时间戳（毫秒），按记忆创建时间过滤。 **约束限制：** 不涉及。 **取值范围：** 0-9223372036854775807。 **默认取值：** 不涉及。 

        :return: The start_time of this ExportFilterConditions.
        :rtype: int
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this ExportFilterConditions.

        **参数解释：** 起始时间戳（毫秒），按记忆创建时间过滤。 **约束限制：** 不涉及。 **取值范围：** 0-9223372036854775807。 **默认取值：** 不涉及。 

        :param start_time: The start_time of this ExportFilterConditions.
        :type start_time: int
        """
        self._start_time = start_time

    @property
    def end_time(self):
        r"""Gets the end_time of this ExportFilterConditions.

        **参数解释：** 结束时间戳（毫秒），按记忆创建时间过滤。 **约束限制：** 不涉及。 **取值范围：** 0-9223372036854775807。 **默认取值：** 不涉及。 

        :return: The end_time of this ExportFilterConditions.
        :rtype: int
        """
        return self._end_time

    @end_time.setter
    def end_time(self, end_time):
        r"""Sets the end_time of this ExportFilterConditions.

        **参数解释：** 结束时间戳（毫秒），按记忆创建时间过滤。 **约束限制：** 不涉及。 **取值范围：** 0-9223372036854775807。 **默认取值：** 不涉及。 

        :param end_time: The end_time of this ExportFilterConditions.
        :type end_time: int
        """
        self._end_time = end_time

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
        if not isinstance(other, ExportFilterConditions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
