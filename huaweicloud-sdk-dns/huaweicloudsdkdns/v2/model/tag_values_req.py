# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class TagValuesReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'key': 'str',
        'values': 'list[str]'
    }

    attribute_map = {
        'key': 'key',
        'values': 'values'
    }

    def __init__(self, key=None, values=None):
        r"""TagValuesReq

        The model defined in huaweicloud sdk

        :param key: **参数解释：** 标签键。 **约束限制：** key不能为空（搜索时不对此参数做校验）。 **取值范围：** - 长度不超过128个字符。 - 取值可以包含任意语种字母、数字、空格，以及_ . : &#x3D; + - @特殊字符。 **默认取值：** 不涉及。
        :type key: str
        :param values: **参数解释：** 标签值列表。 该字段为字符串数组，每个元素为一个标签值，与对应的标签键配合使用用于资源筛选。标签值长度不超过255个字符，取值可以包含任意语种字母、数字、空格，以及_ . : / &#x3D; + - @特殊字符。 **约束限制：** - &amp;ast;为系统保留字符。 - 如果里面的value是以&amp;ast;开头时，表示按照&amp;ast;后面的值全模糊匹配。 - 如果values缺失，则表示匹配任意值。 - value之间为或的关系。
        :type values: list[str]
        """
        
        

        self._key = None
        self._values = None
        self.discriminator = None

        if key is not None:
            self.key = key
        if values is not None:
            self.values = values

    @property
    def key(self):
        r"""Gets the key of this TagValuesReq.

        **参数解释：** 标签键。 **约束限制：** key不能为空（搜索时不对此参数做校验）。 **取值范围：** - 长度不超过128个字符。 - 取值可以包含任意语种字母、数字、空格，以及_ . : = + - @特殊字符。 **默认取值：** 不涉及。

        :return: The key of this TagValuesReq.
        :rtype: str
        """
        return self._key

    @key.setter
    def key(self, key):
        r"""Sets the key of this TagValuesReq.

        **参数解释：** 标签键。 **约束限制：** key不能为空（搜索时不对此参数做校验）。 **取值范围：** - 长度不超过128个字符。 - 取值可以包含任意语种字母、数字、空格，以及_ . : = + - @特殊字符。 **默认取值：** 不涉及。

        :param key: The key of this TagValuesReq.
        :type key: str
        """
        self._key = key

    @property
    def values(self):
        r"""Gets the values of this TagValuesReq.

        **参数解释：** 标签值列表。 该字段为字符串数组，每个元素为一个标签值，与对应的标签键配合使用用于资源筛选。标签值长度不超过255个字符，取值可以包含任意语种字母、数字、空格，以及_ . : / = + - @特殊字符。 **约束限制：** - &ast;为系统保留字符。 - 如果里面的value是以&ast;开头时，表示按照&ast;后面的值全模糊匹配。 - 如果values缺失，则表示匹配任意值。 - value之间为或的关系。

        :return: The values of this TagValuesReq.
        :rtype: list[str]
        """
        return self._values

    @values.setter
    def values(self, values):
        r"""Sets the values of this TagValuesReq.

        **参数解释：** 标签值列表。 该字段为字符串数组，每个元素为一个标签值，与对应的标签键配合使用用于资源筛选。标签值长度不超过255个字符，取值可以包含任意语种字母、数字、空格，以及_ . : / = + - @特殊字符。 **约束限制：** - &ast;为系统保留字符。 - 如果里面的value是以&ast;开头时，表示按照&ast;后面的值全模糊匹配。 - 如果values缺失，则表示匹配任意值。 - value之间为或的关系。

        :param values: The values of this TagValuesReq.
        :type values: list[str]
        """
        self._values = values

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
        if not isinstance(other, TagValuesReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
