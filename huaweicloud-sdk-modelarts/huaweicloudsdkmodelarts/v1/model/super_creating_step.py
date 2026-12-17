# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SuperCreatingStep:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'step': 'int',
        'type': 'str'
    }

    attribute_map = {
        'step': 'step',
        'type': 'type'
    }

    def __init__(self, step=None, type=None):
        r"""SuperCreatingStep

        The model defined in huaweicloud sdk

        :param step: **参数解释**：超节点的规模大小。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type step: int
        :param type: **参数解释**：超节点的类型。 **约束限制**：不涉及。 **取值范围**：可选值如下： - hyperinstance：超节点。 **默认取值**：不涉及。
        :type type: str
        """
        
        

        self._step = None
        self._type = None
        self.discriminator = None

        self.step = step
        self.type = type

    @property
    def step(self):
        r"""Gets the step of this SuperCreatingStep.

        **参数解释**：超节点的规模大小。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The step of this SuperCreatingStep.
        :rtype: int
        """
        return self._step

    @step.setter
    def step(self, step):
        r"""Sets the step of this SuperCreatingStep.

        **参数解释**：超节点的规模大小。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param step: The step of this SuperCreatingStep.
        :type step: int
        """
        self._step = step

    @property
    def type(self):
        r"""Gets the type of this SuperCreatingStep.

        **参数解释**：超节点的类型。 **约束限制**：不涉及。 **取值范围**：可选值如下： - hyperinstance：超节点。 **默认取值**：不涉及。

        :return: The type of this SuperCreatingStep.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this SuperCreatingStep.

        **参数解释**：超节点的类型。 **约束限制**：不涉及。 **取值范围**：可选值如下： - hyperinstance：超节点。 **默认取值**：不涉及。

        :param type: The type of this SuperCreatingStep.
        :type type: str
        """
        self._type = type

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
        if not isinstance(other, SuperCreatingStep):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
