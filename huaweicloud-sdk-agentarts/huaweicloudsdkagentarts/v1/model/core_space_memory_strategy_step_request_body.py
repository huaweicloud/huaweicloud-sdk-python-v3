# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CoreSpaceMemoryStrategyStepRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'step_order': 'int',
        'instruction': 'str'
    }

    attribute_map = {
        'step_order': 'step_order',
        'instruction': 'instruction'
    }

    def __init__(self, step_order=None, instruction=None):
        r"""CoreSpaceMemoryStrategyStepRequestBody

        The model defined in huaweicloud sdk

        :param step_order: **参数解释：** 步骤执行顺序，从 1 开始。 **约束限制：** - steps 数组长度必须与所选 strategy_type 的内置模板步数一致：   semantic: 2步, summary: 1步, user_preference: 2步, episodic: 3步, procedural: 2步 - step_order 不可重复，且顺序须与模板一致。 - 每个 step 仅可自定义 instruction，其余属性继承自内置模板 **取值范围：** 1-20 **默认取值：** 不涉及。 
        :type step_order: int
        :param instruction: **参数解释：** 步骤指令（Prompt 模板）。 **约束限制：** 不涉及。 **取值范围：** 支持中文字符、英文字母、数字及常用标点符号，长度0-50000字符。 **默认取值：** 不传使用默认模板，可通过获取内置记忆策略列表接口查看默认模板内容。 
        :type instruction: str
        """
        
        

        self._step_order = None
        self._instruction = None
        self.discriminator = None

        self.step_order = step_order
        if instruction is not None:
            self.instruction = instruction

    @property
    def step_order(self):
        r"""Gets the step_order of this CoreSpaceMemoryStrategyStepRequestBody.

        **参数解释：** 步骤执行顺序，从 1 开始。 **约束限制：** - steps 数组长度必须与所选 strategy_type 的内置模板步数一致：   semantic: 2步, summary: 1步, user_preference: 2步, episodic: 3步, procedural: 2步 - step_order 不可重复，且顺序须与模板一致。 - 每个 step 仅可自定义 instruction，其余属性继承自内置模板 **取值范围：** 1-20 **默认取值：** 不涉及。 

        :return: The step_order of this CoreSpaceMemoryStrategyStepRequestBody.
        :rtype: int
        """
        return self._step_order

    @step_order.setter
    def step_order(self, step_order):
        r"""Sets the step_order of this CoreSpaceMemoryStrategyStepRequestBody.

        **参数解释：** 步骤执行顺序，从 1 开始。 **约束限制：** - steps 数组长度必须与所选 strategy_type 的内置模板步数一致：   semantic: 2步, summary: 1步, user_preference: 2步, episodic: 3步, procedural: 2步 - step_order 不可重复，且顺序须与模板一致。 - 每个 step 仅可自定义 instruction，其余属性继承自内置模板 **取值范围：** 1-20 **默认取值：** 不涉及。 

        :param step_order: The step_order of this CoreSpaceMemoryStrategyStepRequestBody.
        :type step_order: int
        """
        self._step_order = step_order

    @property
    def instruction(self):
        r"""Gets the instruction of this CoreSpaceMemoryStrategyStepRequestBody.

        **参数解释：** 步骤指令（Prompt 模板）。 **约束限制：** 不涉及。 **取值范围：** 支持中文字符、英文字母、数字及常用标点符号，长度0-50000字符。 **默认取值：** 不传使用默认模板，可通过获取内置记忆策略列表接口查看默认模板内容。 

        :return: The instruction of this CoreSpaceMemoryStrategyStepRequestBody.
        :rtype: str
        """
        return self._instruction

    @instruction.setter
    def instruction(self, instruction):
        r"""Sets the instruction of this CoreSpaceMemoryStrategyStepRequestBody.

        **参数解释：** 步骤指令（Prompt 模板）。 **约束限制：** 不涉及。 **取值范围：** 支持中文字符、英文字母、数字及常用标点符号，长度0-50000字符。 **默认取值：** 不传使用默认模板，可通过获取内置记忆策略列表接口查看默认模板内容。 

        :param instruction: The instruction of this CoreSpaceMemoryStrategyStepRequestBody.
        :type instruction: str
        """
        self._instruction = instruction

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
        if not isinstance(other, CoreSpaceMemoryStrategyStepRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
