# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreSpaceBuiltinMemoryStrategy:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'name': 'str',
        'type': 'str',
        'steps': 'list[CoreSpaceBuiltinMemoryStrategyStep]'
    }

    attribute_map = {
        'id': 'id',
        'name': 'name',
        'type': 'type',
        'steps': 'steps'
    }

    def __init__(self, id=None, name=None, type=None, steps=None):
        r"""CoreSpaceBuiltinMemoryStrategy

        The model defined in huaweicloud sdk

        :param id: **参数解释：** 策略 ID，唯一标识一个记忆策略。 **取值范围：** 不涉及。 
        :type id: str
        :param name: **参数解释：** 策略名称，用于标识和区分不同的记忆策略。 **取值范围：** 不涉及。 
        :type name: str
        :param type: **参数解释：** 策略类型，决定记忆策略的处理方式和执行流程。 - **semantic**：语义记忆提取（extraction → consolidation） - **user_preference**：用户偏好提取（extraction → consolidation） - **summary**：会话摘要生成（consolidation） - **episodic**：情景记忆提取（extraction → consolidation → reflection） - **procedural**：程序性记忆提取（extraction → consolidation） **取值范围：** 不涉及。 
        :type type: str
        :param steps: **参数解释：** 策略步骤列表，数组长度0-10个，按 step_order 顺序执行。 
        :type steps: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceBuiltinMemoryStrategyStep`]
        """
        
        

        self._id = None
        self._name = None
        self._type = None
        self._steps = None
        self.discriminator = None

        self.id = id
        self.name = name
        self.type = type
        if steps is not None:
            self.steps = steps

    @property
    def id(self):
        r"""Gets the id of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略 ID，唯一标识一个记忆策略。 **取值范围：** 不涉及。 

        :return: The id of this CoreSpaceBuiltinMemoryStrategy.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略 ID，唯一标识一个记忆策略。 **取值范围：** 不涉及。 

        :param id: The id of this CoreSpaceBuiltinMemoryStrategy.
        :type id: str
        """
        self._id = id

    @property
    def name(self):
        r"""Gets the name of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略名称，用于标识和区分不同的记忆策略。 **取值范围：** 不涉及。 

        :return: The name of this CoreSpaceBuiltinMemoryStrategy.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略名称，用于标识和区分不同的记忆策略。 **取值范围：** 不涉及。 

        :param name: The name of this CoreSpaceBuiltinMemoryStrategy.
        :type name: str
        """
        self._name = name

    @property
    def type(self):
        r"""Gets the type of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略类型，决定记忆策略的处理方式和执行流程。 - **semantic**：语义记忆提取（extraction → consolidation） - **user_preference**：用户偏好提取（extraction → consolidation） - **summary**：会话摘要生成（consolidation） - **episodic**：情景记忆提取（extraction → consolidation → reflection） - **procedural**：程序性记忆提取（extraction → consolidation） **取值范围：** 不涉及。 

        :return: The type of this CoreSpaceBuiltinMemoryStrategy.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略类型，决定记忆策略的处理方式和执行流程。 - **semantic**：语义记忆提取（extraction → consolidation） - **user_preference**：用户偏好提取（extraction → consolidation） - **summary**：会话摘要生成（consolidation） - **episodic**：情景记忆提取（extraction → consolidation → reflection） - **procedural**：程序性记忆提取（extraction → consolidation） **取值范围：** 不涉及。 

        :param type: The type of this CoreSpaceBuiltinMemoryStrategy.
        :type type: str
        """
        self._type = type

    @property
    def steps(self):
        r"""Gets the steps of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略步骤列表，数组长度0-10个，按 step_order 顺序执行。 

        :return: The steps of this CoreSpaceBuiltinMemoryStrategy.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceBuiltinMemoryStrategyStep`]
        """
        return self._steps

    @steps.setter
    def steps(self, steps):
        r"""Sets the steps of this CoreSpaceBuiltinMemoryStrategy.

        **参数解释：** 策略步骤列表，数组长度0-10个，按 step_order 顺序执行。 

        :param steps: The steps of this CoreSpaceBuiltinMemoryStrategy.
        :type steps: list[:class:`huaweicloudsdkagentarts.v1.CoreSpaceBuiltinMemoryStrategyStep`]
        """
        self._steps = steps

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
        if not isinstance(other, CoreSpaceBuiltinMemoryStrategy):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
