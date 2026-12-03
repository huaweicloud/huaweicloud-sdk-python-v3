# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListCoreToolSupportedFeaturesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'tool_id': 'str',
        'limit': 'int',
        'offset': 'int'
    }

    attribute_map = {
        'tool_id': 'tool_id',
        'limit': 'limit',
        'offset': 'offset'
    }

    def __init__(self, tool_id=None, limit=None, offset=None):
        r"""ListCoreToolSupportedFeaturesRequest

        The model defined in huaweicloud sdk

        :param tool_id: **参数解释：** 工具的唯一标识符。 代码解释器或者浏览器工具列表页中对应的ID。 **约束限制：** 不涉及。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。  **默认取值：** 不涉及。
        :type tool_id: str
        :param limit: **参数解释：** 分页查询时每页返回的记录数量，用于控制单次查询返回的数据量。 **约束限制：** 不涉及。 **取值范围：** 正整数，取值范围为1-1000。 **默认取值：** 1000。
        :type limit: int
        :param offset: **参数解释：** 返回结果偏移量。 用于分页查询时指定返回结果的起始位置，表示从第几条记录开始返回。 **约束限制：** 必须为非负整数。 **取值范围：** 0-100000。 **默认取值：** 0。 
        :type offset: int
        """
        
        

        self._tool_id = None
        self._limit = None
        self._offset = None
        self.discriminator = None

        self.tool_id = tool_id
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset

    @property
    def tool_id(self):
        r"""Gets the tool_id of this ListCoreToolSupportedFeaturesRequest.

        **参数解释：** 工具的唯一标识符。 代码解释器或者浏览器工具列表页中对应的ID。 **约束限制：** 不涉及。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。  **默认取值：** 不涉及。

        :return: The tool_id of this ListCoreToolSupportedFeaturesRequest.
        :rtype: str
        """
        return self._tool_id

    @tool_id.setter
    def tool_id(self, tool_id):
        r"""Sets the tool_id of this ListCoreToolSupportedFeaturesRequest.

        **参数解释：** 工具的唯一标识符。 代码解释器或者浏览器工具列表页中对应的ID。 **约束限制：** 不涉及。 **取值范围：** 匹配标准的UUID格式（8-4-4-4-12的十六进制数字串，由连字符分隔），符合正则条件^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$。  **默认取值：** 不涉及。

        :param tool_id: The tool_id of this ListCoreToolSupportedFeaturesRequest.
        :type tool_id: str
        """
        self._tool_id = tool_id

    @property
    def limit(self):
        r"""Gets the limit of this ListCoreToolSupportedFeaturesRequest.

        **参数解释：** 分页查询时每页返回的记录数量，用于控制单次查询返回的数据量。 **约束限制：** 不涉及。 **取值范围：** 正整数，取值范围为1-1000。 **默认取值：** 1000。

        :return: The limit of this ListCoreToolSupportedFeaturesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListCoreToolSupportedFeaturesRequest.

        **参数解释：** 分页查询时每页返回的记录数量，用于控制单次查询返回的数据量。 **约束限制：** 不涉及。 **取值范围：** 正整数，取值范围为1-1000。 **默认取值：** 1000。

        :param limit: The limit of this ListCoreToolSupportedFeaturesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ListCoreToolSupportedFeaturesRequest.

        **参数解释：** 返回结果偏移量。 用于分页查询时指定返回结果的起始位置，表示从第几条记录开始返回。 **约束限制：** 必须为非负整数。 **取值范围：** 0-100000。 **默认取值：** 0。 

        :return: The offset of this ListCoreToolSupportedFeaturesRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ListCoreToolSupportedFeaturesRequest.

        **参数解释：** 返回结果偏移量。 用于分页查询时指定返回结果的起始位置，表示从第几条记录开始返回。 **约束限制：** 必须为非负整数。 **取值范围：** 0-100000。 **默认取值：** 0。 

        :param offset: The offset of this ListCoreToolSupportedFeaturesRequest.
        :type offset: int
        """
        self._offset = offset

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
        if not isinstance(other, ListCoreToolSupportedFeaturesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
