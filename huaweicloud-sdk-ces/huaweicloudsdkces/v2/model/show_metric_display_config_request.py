# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowMetricDisplayConfigRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'namespace': 'str'
    }

    attribute_map = {
        'namespace': 'namespace'
    }

    def __init__(self, namespace=None):
        r"""ShowMetricDisplayConfigRequest

        The model defined in huaweicloud sdk

        :param namespace: **参数解释** 命名空间。 **约束限制** 不涉及 **取值范围** 格式为service.item，service和item以点号拼接组成。 以字母（大写或小写）开头，后面可以跟零个或多个字母（大写或小写）、数字、下划线（_），长度为[3,32]个字符。 **默认取值** 不涉及 
        :type namespace: str
        """
        
        

        self._namespace = None
        self.discriminator = None

        self.namespace = namespace

    @property
    def namespace(self):
        r"""Gets the namespace of this ShowMetricDisplayConfigRequest.

        **参数解释** 命名空间。 **约束限制** 不涉及 **取值范围** 格式为service.item，service和item以点号拼接组成。 以字母（大写或小写）开头，后面可以跟零个或多个字母（大写或小写）、数字、下划线（_），长度为[3,32]个字符。 **默认取值** 不涉及 

        :return: The namespace of this ShowMetricDisplayConfigRequest.
        :rtype: str
        """
        return self._namespace

    @namespace.setter
    def namespace(self, namespace):
        r"""Sets the namespace of this ShowMetricDisplayConfigRequest.

        **参数解释** 命名空间。 **约束限制** 不涉及 **取值范围** 格式为service.item，service和item以点号拼接组成。 以字母（大写或小写）开头，后面可以跟零个或多个字母（大写或小写）、数字、下划线（_），长度为[3,32]个字符。 **默认取值** 不涉及 

        :param namespace: The namespace of this ShowMetricDisplayConfigRequest.
        :type namespace: str
        """
        self._namespace = namespace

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
        if not isinstance(other, ShowMetricDisplayConfigRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
