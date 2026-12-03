# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreSpaceRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'description': 'str',
        'message_ttl_hours': 'int',
        'memory_extract_enabled': 'bool',
        'auth_type': 'str',
        'memory_extract_idle_seconds': 'int',
        'memory_extract_max_tokens': 'int',
        'memory_extract_max_messages': 'int',
        'tags': 'list[CoreSpaceTag]',
        'memory_strategies_builtin': 'list[str]',
        'model_configuration': 'UpdateSpaceModelConfiguration'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'message_ttl_hours': 'message_ttl_hours',
        'memory_extract_enabled': 'memory_extract_enabled',
        'auth_type': 'auth_type',
        'memory_extract_idle_seconds': 'memory_extract_idle_seconds',
        'memory_extract_max_tokens': 'memory_extract_max_tokens',
        'memory_extract_max_messages': 'memory_extract_max_messages',
        'tags': 'tags',
        'memory_strategies_builtin': 'memory_strategies_builtin',
        'model_configuration': 'model_configuration'
    }

    def __init__(self, name=None, description=None, message_ttl_hours=None, memory_extract_enabled=None, auth_type=None, memory_extract_idle_seconds=None, memory_extract_max_tokens=None, memory_extract_max_messages=None, tags=None, memory_strategies_builtin=None, model_configuration=None):
        r"""UpdateCoreSpaceRequestBody

        The model defined in huaweicloud sdk

        :param name: **参数解释：**  记忆库名称。 **约束限制：**  支持字母、数字和中划线。 **取值范围：**  长度1-48字符。 **默认取值：** 不涉及。 
        :type name: str
        :param description: **参数解释：** 记忆库描述。 **约束限制：** 不涉及。 **取值范围：** 长度1-1000字符。 **默认取值：** 不涉及。 
        :type description: str
        :param message_ttl_hours: **参数解释：** 消息过期时间（小时）。 **约束限制：** 不涉及。 **取值范围：** 1-8760 **默认取值：** 不涉及。 
        :type message_ttl_hours: int
        :param memory_extract_enabled: **参数解释：** 是否开启记忆抽取。 **约束限制：** 不涉及。 **取值范围：** - true: 开启记忆抽取 - false: 关闭记忆抽取 **默认取值：** 不涉及。 
        :type memory_extract_enabled: bool
        :param auth_type: **参数解释：** 认证方式。 **约束限制：** 只接受 auth_type 从 api_key 变为 iam（单向升级约束）,不支持 iam→api_key 回退。 当认证方式从api_key升级到iam时，宽限期由 api_key_expire_at 时间字段管理，默认7天宽限期。 **取值范围：** - iam: IAM 认证。 **默认取值：** 不涉及。 
        :type auth_type: str
        :param memory_extract_idle_seconds: **参数解释：**  触发记忆抽取空闲时间（秒）。 **约束限制：**  不涉及。 **取值范围：**  10-86400（24小时） **默认取值：** 不涉及。 
        :type memory_extract_idle_seconds: int
        :param memory_extract_max_tokens: **参数解释：** 触发记忆抽取最大累计 token 数。 **约束限制：** 不涉及。 **取值范围：** 1000-1073741824 **默认取值：** 不涉及。 
        :type memory_extract_max_tokens: int
        :param memory_extract_max_messages: **参数解释：** 触发记忆抽取最大累计消息数。 **约束限制：** 不涉及。 **取值范围：** 3-10000 **默认取值：** 不涉及。 
        :type memory_extract_max_messages: int
        :param tags: **参数解释：** 记忆库标签列表，用于对记忆库进行分类和标识，每个标签由key和value组成。 **约束限制：** 数组长度0-20个；键最大长度36字符，不允许为空；值最大长度43字符，可以为空。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTag`]
        :param memory_strategies_builtin: **参数解释：** 内置策略类型列表。 **约束限制：** 数组长度0-10个。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 
        :type memory_strategies_builtin: list[str]
        :param model_configuration: 
        :type model_configuration: :class:`huaweicloudsdkagentarts.v1.UpdateSpaceModelConfiguration`
        """
        
        

        self._name = None
        self._description = None
        self._message_ttl_hours = None
        self._memory_extract_enabled = None
        self._auth_type = None
        self._memory_extract_idle_seconds = None
        self._memory_extract_max_tokens = None
        self._memory_extract_max_messages = None
        self._tags = None
        self._memory_strategies_builtin = None
        self._model_configuration = None
        self.discriminator = None

        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if message_ttl_hours is not None:
            self.message_ttl_hours = message_ttl_hours
        if memory_extract_enabled is not None:
            self.memory_extract_enabled = memory_extract_enabled
        if auth_type is not None:
            self.auth_type = auth_type
        if memory_extract_idle_seconds is not None:
            self.memory_extract_idle_seconds = memory_extract_idle_seconds
        if memory_extract_max_tokens is not None:
            self.memory_extract_max_tokens = memory_extract_max_tokens
        if memory_extract_max_messages is not None:
            self.memory_extract_max_messages = memory_extract_max_messages
        if tags is not None:
            self.tags = tags
        if memory_strategies_builtin is not None:
            self.memory_strategies_builtin = memory_strategies_builtin
        if model_configuration is not None:
            self.model_configuration = model_configuration

    @property
    def name(self):
        r"""Gets the name of this UpdateCoreSpaceRequestBody.

        **参数解释：**  记忆库名称。 **约束限制：**  支持字母、数字和中划线。 **取值范围：**  长度1-48字符。 **默认取值：** 不涉及。 

        :return: The name of this UpdateCoreSpaceRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateCoreSpaceRequestBody.

        **参数解释：**  记忆库名称。 **约束限制：**  支持字母、数字和中划线。 **取值范围：**  长度1-48字符。 **默认取值：** 不涉及。 

        :param name: The name of this UpdateCoreSpaceRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this UpdateCoreSpaceRequestBody.

        **参数解释：** 记忆库描述。 **约束限制：** 不涉及。 **取值范围：** 长度1-1000字符。 **默认取值：** 不涉及。 

        :return: The description of this UpdateCoreSpaceRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateCoreSpaceRequestBody.

        **参数解释：** 记忆库描述。 **约束限制：** 不涉及。 **取值范围：** 长度1-1000字符。 **默认取值：** 不涉及。 

        :param description: The description of this UpdateCoreSpaceRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def message_ttl_hours(self):
        r"""Gets the message_ttl_hours of this UpdateCoreSpaceRequestBody.

        **参数解释：** 消息过期时间（小时）。 **约束限制：** 不涉及。 **取值范围：** 1-8760 **默认取值：** 不涉及。 

        :return: The message_ttl_hours of this UpdateCoreSpaceRequestBody.
        :rtype: int
        """
        return self._message_ttl_hours

    @message_ttl_hours.setter
    def message_ttl_hours(self, message_ttl_hours):
        r"""Sets the message_ttl_hours of this UpdateCoreSpaceRequestBody.

        **参数解释：** 消息过期时间（小时）。 **约束限制：** 不涉及。 **取值范围：** 1-8760 **默认取值：** 不涉及。 

        :param message_ttl_hours: The message_ttl_hours of this UpdateCoreSpaceRequestBody.
        :type message_ttl_hours: int
        """
        self._message_ttl_hours = message_ttl_hours

    @property
    def memory_extract_enabled(self):
        r"""Gets the memory_extract_enabled of this UpdateCoreSpaceRequestBody.

        **参数解释：** 是否开启记忆抽取。 **约束限制：** 不涉及。 **取值范围：** - true: 开启记忆抽取 - false: 关闭记忆抽取 **默认取值：** 不涉及。 

        :return: The memory_extract_enabled of this UpdateCoreSpaceRequestBody.
        :rtype: bool
        """
        return self._memory_extract_enabled

    @memory_extract_enabled.setter
    def memory_extract_enabled(self, memory_extract_enabled):
        r"""Sets the memory_extract_enabled of this UpdateCoreSpaceRequestBody.

        **参数解释：** 是否开启记忆抽取。 **约束限制：** 不涉及。 **取值范围：** - true: 开启记忆抽取 - false: 关闭记忆抽取 **默认取值：** 不涉及。 

        :param memory_extract_enabled: The memory_extract_enabled of this UpdateCoreSpaceRequestBody.
        :type memory_extract_enabled: bool
        """
        self._memory_extract_enabled = memory_extract_enabled

    @property
    def auth_type(self):
        r"""Gets the auth_type of this UpdateCoreSpaceRequestBody.

        **参数解释：** 认证方式。 **约束限制：** 只接受 auth_type 从 api_key 变为 iam（单向升级约束）,不支持 iam→api_key 回退。 当认证方式从api_key升级到iam时，宽限期由 api_key_expire_at 时间字段管理，默认7天宽限期。 **取值范围：** - iam: IAM 认证。 **默认取值：** 不涉及。 

        :return: The auth_type of this UpdateCoreSpaceRequestBody.
        :rtype: str
        """
        return self._auth_type

    @auth_type.setter
    def auth_type(self, auth_type):
        r"""Sets the auth_type of this UpdateCoreSpaceRequestBody.

        **参数解释：** 认证方式。 **约束限制：** 只接受 auth_type 从 api_key 变为 iam（单向升级约束）,不支持 iam→api_key 回退。 当认证方式从api_key升级到iam时，宽限期由 api_key_expire_at 时间字段管理，默认7天宽限期。 **取值范围：** - iam: IAM 认证。 **默认取值：** 不涉及。 

        :param auth_type: The auth_type of this UpdateCoreSpaceRequestBody.
        :type auth_type: str
        """
        self._auth_type = auth_type

    @property
    def memory_extract_idle_seconds(self):
        r"""Gets the memory_extract_idle_seconds of this UpdateCoreSpaceRequestBody.

        **参数解释：**  触发记忆抽取空闲时间（秒）。 **约束限制：**  不涉及。 **取值范围：**  10-86400（24小时） **默认取值：** 不涉及。 

        :return: The memory_extract_idle_seconds of this UpdateCoreSpaceRequestBody.
        :rtype: int
        """
        return self._memory_extract_idle_seconds

    @memory_extract_idle_seconds.setter
    def memory_extract_idle_seconds(self, memory_extract_idle_seconds):
        r"""Sets the memory_extract_idle_seconds of this UpdateCoreSpaceRequestBody.

        **参数解释：**  触发记忆抽取空闲时间（秒）。 **约束限制：**  不涉及。 **取值范围：**  10-86400（24小时） **默认取值：** 不涉及。 

        :param memory_extract_idle_seconds: The memory_extract_idle_seconds of this UpdateCoreSpaceRequestBody.
        :type memory_extract_idle_seconds: int
        """
        self._memory_extract_idle_seconds = memory_extract_idle_seconds

    @property
    def memory_extract_max_tokens(self):
        r"""Gets the memory_extract_max_tokens of this UpdateCoreSpaceRequestBody.

        **参数解释：** 触发记忆抽取最大累计 token 数。 **约束限制：** 不涉及。 **取值范围：** 1000-1073741824 **默认取值：** 不涉及。 

        :return: The memory_extract_max_tokens of this UpdateCoreSpaceRequestBody.
        :rtype: int
        """
        return self._memory_extract_max_tokens

    @memory_extract_max_tokens.setter
    def memory_extract_max_tokens(self, memory_extract_max_tokens):
        r"""Sets the memory_extract_max_tokens of this UpdateCoreSpaceRequestBody.

        **参数解释：** 触发记忆抽取最大累计 token 数。 **约束限制：** 不涉及。 **取值范围：** 1000-1073741824 **默认取值：** 不涉及。 

        :param memory_extract_max_tokens: The memory_extract_max_tokens of this UpdateCoreSpaceRequestBody.
        :type memory_extract_max_tokens: int
        """
        self._memory_extract_max_tokens = memory_extract_max_tokens

    @property
    def memory_extract_max_messages(self):
        r"""Gets the memory_extract_max_messages of this UpdateCoreSpaceRequestBody.

        **参数解释：** 触发记忆抽取最大累计消息数。 **约束限制：** 不涉及。 **取值范围：** 3-10000 **默认取值：** 不涉及。 

        :return: The memory_extract_max_messages of this UpdateCoreSpaceRequestBody.
        :rtype: int
        """
        return self._memory_extract_max_messages

    @memory_extract_max_messages.setter
    def memory_extract_max_messages(self, memory_extract_max_messages):
        r"""Sets the memory_extract_max_messages of this UpdateCoreSpaceRequestBody.

        **参数解释：** 触发记忆抽取最大累计消息数。 **约束限制：** 不涉及。 **取值范围：** 3-10000 **默认取值：** 不涉及。 

        :param memory_extract_max_messages: The memory_extract_max_messages of this UpdateCoreSpaceRequestBody.
        :type memory_extract_max_messages: int
        """
        self._memory_extract_max_messages = memory_extract_max_messages

    @property
    def tags(self):
        r"""Gets the tags of this UpdateCoreSpaceRequestBody.

        **参数解释：** 记忆库标签列表，用于对记忆库进行分类和标识，每个标签由key和value组成。 **约束限制：** 数组长度0-20个；键最大长度36字符，不允许为空；值最大长度43字符，可以为空。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The tags of this UpdateCoreSpaceRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this UpdateCoreSpaceRequestBody.

        **参数解释：** 记忆库标签列表，用于对记忆库进行分类和标识，每个标签由key和value组成。 **约束限制：** 数组长度0-20个；键最大长度36字符，不允许为空；值最大长度43字符，可以为空。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param tags: The tags of this UpdateCoreSpaceRequestBody.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceTag`]
        """
        self._tags = tags

    @property
    def memory_strategies_builtin(self):
        r"""Gets the memory_strategies_builtin of this UpdateCoreSpaceRequestBody.

        **参数解释：** 内置策略类型列表。 **约束限制：** 数组长度0-10个。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :return: The memory_strategies_builtin of this UpdateCoreSpaceRequestBody.
        :rtype: list[str]
        """
        return self._memory_strategies_builtin

    @memory_strategies_builtin.setter
    def memory_strategies_builtin(self, memory_strategies_builtin):
        r"""Sets the memory_strategies_builtin of this UpdateCoreSpaceRequestBody.

        **参数解释：** 内置策略类型列表。 **约束限制：** 数组长度0-10个。 **取值范围：** 不涉及。 **默认取值：** 不涉及。 

        :param memory_strategies_builtin: The memory_strategies_builtin of this UpdateCoreSpaceRequestBody.
        :type memory_strategies_builtin: list[str]
        """
        self._memory_strategies_builtin = memory_strategies_builtin

    @property
    def model_configuration(self):
        r"""Gets the model_configuration of this UpdateCoreSpaceRequestBody.

        :return: The model_configuration of this UpdateCoreSpaceRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.UpdateSpaceModelConfiguration`
        """
        return self._model_configuration

    @model_configuration.setter
    def model_configuration(self, model_configuration):
        r"""Sets the model_configuration of this UpdateCoreSpaceRequestBody.

        :param model_configuration: The model_configuration of this UpdateCoreSpaceRequestBody.
        :type model_configuration: :class:`huaweicloudsdkagentarts.v1.UpdateSpaceModelConfiguration`
        """
        self._model_configuration = model_configuration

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
        if not isinstance(other, UpdateCoreSpaceRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
