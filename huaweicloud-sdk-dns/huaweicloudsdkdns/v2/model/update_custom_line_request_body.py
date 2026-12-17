# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCustomLineRequestBody:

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
        'ip_segments': 'list[str]',
        'description': 'str'
    }

    attribute_map = {
        'name': 'name',
        'ip_segments': 'ip_segments',
        'description': 'description'
    }

    def __init__(self, name=None, ip_segments=None, description=None):
        r"""UpdateCustomLineRequestBody

        The model defined in huaweicloud sdk

        :param name: **参数解释：** 解析线路名称。 **约束限制：** 不涉及。 **取值范围：** 长度限制为1～80个字符，只允许包含中文、字母、数字、&#39;-&#39;、&#39;_&#39;、&#39;.&#39;字符。 **默认取值：** 不涉及。
        :type name: str
        :param ip_segments: **参数解释：** IP地址段。 该字段为字符串数组，每个元素为一个IP地址段，用于自定义线路的IP解析范围。 **约束限制：** - 以“-”分隔，小IP地址在前，大IP地址在后。 - IP段之间不能有交叉。 - 当只有一个IP时，填写IP1-IP1。 - 目前只支持IPv4。
        :type ip_segments: list[str]
        :param description: **参数解释：** 自定义线路的描述信息。 **约束限制：** 不涉及。 **取值范围：** 长度不超过255个字符。 **默认取值：** 不涉及。
        :type description: str
        """
        
        

        self._name = None
        self._ip_segments = None
        self._description = None
        self.discriminator = None

        if name is not None:
            self.name = name
        if ip_segments is not None:
            self.ip_segments = ip_segments
        if description is not None:
            self.description = description

    @property
    def name(self):
        r"""Gets the name of this UpdateCustomLineRequestBody.

        **参数解释：** 解析线路名称。 **约束限制：** 不涉及。 **取值范围：** 长度限制为1～80个字符，只允许包含中文、字母、数字、'-'、'_'、'.'字符。 **默认取值：** 不涉及。

        :return: The name of this UpdateCustomLineRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateCustomLineRequestBody.

        **参数解释：** 解析线路名称。 **约束限制：** 不涉及。 **取值范围：** 长度限制为1～80个字符，只允许包含中文、字母、数字、'-'、'_'、'.'字符。 **默认取值：** 不涉及。

        :param name: The name of this UpdateCustomLineRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def ip_segments(self):
        r"""Gets the ip_segments of this UpdateCustomLineRequestBody.

        **参数解释：** IP地址段。 该字段为字符串数组，每个元素为一个IP地址段，用于自定义线路的IP解析范围。 **约束限制：** - 以“-”分隔，小IP地址在前，大IP地址在后。 - IP段之间不能有交叉。 - 当只有一个IP时，填写IP1-IP1。 - 目前只支持IPv4。

        :return: The ip_segments of this UpdateCustomLineRequestBody.
        :rtype: list[str]
        """
        return self._ip_segments

    @ip_segments.setter
    def ip_segments(self, ip_segments):
        r"""Sets the ip_segments of this UpdateCustomLineRequestBody.

        **参数解释：** IP地址段。 该字段为字符串数组，每个元素为一个IP地址段，用于自定义线路的IP解析范围。 **约束限制：** - 以“-”分隔，小IP地址在前，大IP地址在后。 - IP段之间不能有交叉。 - 当只有一个IP时，填写IP1-IP1。 - 目前只支持IPv4。

        :param ip_segments: The ip_segments of this UpdateCustomLineRequestBody.
        :type ip_segments: list[str]
        """
        self._ip_segments = ip_segments

    @property
    def description(self):
        r"""Gets the description of this UpdateCustomLineRequestBody.

        **参数解释：** 自定义线路的描述信息。 **约束限制：** 不涉及。 **取值范围：** 长度不超过255个字符。 **默认取值：** 不涉及。

        :return: The description of this UpdateCustomLineRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateCustomLineRequestBody.

        **参数解释：** 自定义线路的描述信息。 **约束限制：** 不涉及。 **取值范围：** 长度不超过255个字符。 **默认取值：** 不涉及。

        :param description: The description of this UpdateCustomLineRequestBody.
        :type description: str
        """
        self._description = description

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
        if not isinstance(other, UpdateCustomLineRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
