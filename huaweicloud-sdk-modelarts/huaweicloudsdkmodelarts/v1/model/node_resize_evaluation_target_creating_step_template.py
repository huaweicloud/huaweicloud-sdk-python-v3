# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeResizeEvaluationTargetCreatingStepTemplate:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'flavor': 'str',
        'creating_steps': 'list[SuperCreatingStep]'
    }

    attribute_map = {
        'flavor': 'flavor',
        'creating_steps': 'creatingSteps'
    }

    def __init__(self, flavor=None, creating_steps=None):
        r"""NodeResizeEvaluationTargetCreatingStepTemplate

        The model defined in huaweicloud sdk

        :param flavor: **参数解释**：超节点的规格。 **取值范围**：不涉及。
        :type flavor: str
        :param creating_steps: **参数解释**：超节点的步长信息。
        :type creating_steps: list[:class:`huaweicloudsdkmodelarts.v1.SuperCreatingStep`]
        """
        
        

        self._flavor = None
        self._creating_steps = None
        self.discriminator = None

        self.flavor = flavor
        self.creating_steps = creating_steps

    @property
    def flavor(self):
        r"""Gets the flavor of this NodeResizeEvaluationTargetCreatingStepTemplate.

        **参数解释**：超节点的规格。 **取值范围**：不涉及。

        :return: The flavor of this NodeResizeEvaluationTargetCreatingStepTemplate.
        :rtype: str
        """
        return self._flavor

    @flavor.setter
    def flavor(self, flavor):
        r"""Sets the flavor of this NodeResizeEvaluationTargetCreatingStepTemplate.

        **参数解释**：超节点的规格。 **取值范围**：不涉及。

        :param flavor: The flavor of this NodeResizeEvaluationTargetCreatingStepTemplate.
        :type flavor: str
        """
        self._flavor = flavor

    @property
    def creating_steps(self):
        r"""Gets the creating_steps of this NodeResizeEvaluationTargetCreatingStepTemplate.

        **参数解释**：超节点的步长信息。

        :return: The creating_steps of this NodeResizeEvaluationTargetCreatingStepTemplate.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.SuperCreatingStep`]
        """
        return self._creating_steps

    @creating_steps.setter
    def creating_steps(self, creating_steps):
        r"""Sets the creating_steps of this NodeResizeEvaluationTargetCreatingStepTemplate.

        **参数解释**：超节点的步长信息。

        :param creating_steps: The creating_steps of this NodeResizeEvaluationTargetCreatingStepTemplate.
        :type creating_steps: list[:class:`huaweicloudsdkmodelarts.v1.SuperCreatingStep`]
        """
        self._creating_steps = creating_steps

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
        if not isinstance(other, NodeResizeEvaluationTargetCreatingStepTemplate):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
