# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCoreBrowserProfileRequestBody:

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
        'tags': 'list[CoreToolsTag]'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'tags': 'tags'
    }

    def __init__(self, name=None, description=None, tags=None):
        r"""CreateCoreBrowserProfileRequestBody

        The model defined in huaweicloud sdk

        :param name: **参数解释：** 浏览器配置的名称。 **约束限制：** 该名称在您的账户中必须是唯一的。 **取值范围：** 符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$，即必须以小写字母开头，小写字母或数字结尾，中间可包含数字、小写字母、中划线，字符长度必须在2-40个字符之间。 **默认取值：** 不涉及。
        :type name: str
        :param description: **参数解释：** 浏览器配置的描述。 **约束限制：** 不涉及。 **取值范围：** 任意字符，长度不能超过4096个字符。 **默认取值：** 不涉及。
        :type description: str
        :param tags: **参数解释：** 资源标签。 **约束限制：** 同一个资源的标签key不能重复、标签列表最多支持20个。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreToolsTag`]
        """
        
        

        self._name = None
        self._description = None
        self._tags = None
        self.discriminator = None

        self.name = name
        if description is not None:
            self.description = description
        if tags is not None:
            self.tags = tags

    @property
    def name(self):
        r"""Gets the name of this CreateCoreBrowserProfileRequestBody.

        **参数解释：** 浏览器配置的名称。 **约束限制：** 该名称在您的账户中必须是唯一的。 **取值范围：** 符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$，即必须以小写字母开头，小写字母或数字结尾，中间可包含数字、小写字母、中划线，字符长度必须在2-40个字符之间。 **默认取值：** 不涉及。

        :return: The name of this CreateCoreBrowserProfileRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateCoreBrowserProfileRequestBody.

        **参数解释：** 浏览器配置的名称。 **约束限制：** 该名称在您的账户中必须是唯一的。 **取值范围：** 符合正则条件^[a-z][a-z0-9-]{0,38}[a-z0-9]$，即必须以小写字母开头，小写字母或数字结尾，中间可包含数字、小写字母、中划线，字符长度必须在2-40个字符之间。 **默认取值：** 不涉及。

        :param name: The name of this CreateCoreBrowserProfileRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateCoreBrowserProfileRequestBody.

        **参数解释：** 浏览器配置的描述。 **约束限制：** 不涉及。 **取值范围：** 任意字符，长度不能超过4096个字符。 **默认取值：** 不涉及。

        :return: The description of this CreateCoreBrowserProfileRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateCoreBrowserProfileRequestBody.

        **参数解释：** 浏览器配置的描述。 **约束限制：** 不涉及。 **取值范围：** 任意字符，长度不能超过4096个字符。 **默认取值：** 不涉及。

        :param description: The description of this CreateCoreBrowserProfileRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def tags(self):
        r"""Gets the tags of this CreateCoreBrowserProfileRequestBody.

        **参数解释：** 资源标签。 **约束限制：** 同一个资源的标签key不能重复、标签列表最多支持20个。

        :return: The tags of this CreateCoreBrowserProfileRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreToolsTag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateCoreBrowserProfileRequestBody.

        **参数解释：** 资源标签。 **约束限制：** 同一个资源的标签key不能重复、标签列表最多支持20个。

        :param tags: The tags of this CreateCoreBrowserProfileRequestBody.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreToolsTag`]
        """
        self._tags = tags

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
        if not isinstance(other, CreateCoreBrowserProfileRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
