# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowPluginRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'pool_name': 'str',
        'template_name': 'str',
        'detail': 'str'
    }

    attribute_map = {
        'pool_name': 'pool_name',
        'template_name': 'template_name',
        'detail': 'detail'
    }

    def __init__(self, pool_name=None, template_name=None, detail=None):
        r"""ShowPluginRequest

        The model defined in huaweicloud sdk

        :param pool_name: **参数解释**：资源池名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type pool_name: str
        :param template_name: **参数解释**：插件模板名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type template_name: str
        :param detail: **参数解释**：若设置为true，获取插件实例的资源占用量。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type detail: str
        """
        
        

        self._pool_name = None
        self._template_name = None
        self._detail = None
        self.discriminator = None

        self.pool_name = pool_name
        self.template_name = template_name
        if detail is not None:
            self.detail = detail

    @property
    def pool_name(self):
        r"""Gets the pool_name of this ShowPluginRequest.

        **参数解释**：资源池名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The pool_name of this ShowPluginRequest.
        :rtype: str
        """
        return self._pool_name

    @pool_name.setter
    def pool_name(self, pool_name):
        r"""Sets the pool_name of this ShowPluginRequest.

        **参数解释**：资源池名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param pool_name: The pool_name of this ShowPluginRequest.
        :type pool_name: str
        """
        self._pool_name = pool_name

    @property
    def template_name(self):
        r"""Gets the template_name of this ShowPluginRequest.

        **参数解释**：插件模板名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The template_name of this ShowPluginRequest.
        :rtype: str
        """
        return self._template_name

    @template_name.setter
    def template_name(self, template_name):
        r"""Sets the template_name of this ShowPluginRequest.

        **参数解释**：插件模板名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param template_name: The template_name of this ShowPluginRequest.
        :type template_name: str
        """
        self._template_name = template_name

    @property
    def detail(self):
        r"""Gets the detail of this ShowPluginRequest.

        **参数解释**：若设置为true，获取插件实例的资源占用量。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The detail of this ShowPluginRequest.
        :rtype: str
        """
        return self._detail

    @detail.setter
    def detail(self, detail):
        r"""Sets the detail of this ShowPluginRequest.

        **参数解释**：若设置为true，获取插件实例的资源占用量。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param detail: The detail of this ShowPluginRequest.
        :type detail: str
        """
        self._detail = detail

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
        if not isinstance(other, ShowPluginRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
