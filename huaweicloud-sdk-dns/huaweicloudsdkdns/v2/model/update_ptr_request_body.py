# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdatePtrRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'ptrdnames': 'list[str]',
        'description': 'str',
        'ttl': 'int'
    }

    attribute_map = {
        'ptrdnames': 'ptrdnames',
        'description': 'description',
        'ttl': 'ttl'
    }

    def __init__(self, ptrdnames=None, description=None, ttl=None):
        r"""UpdatePtrRequestBody

        The model defined in huaweicloud sdk

        :param ptrdnames: **参数解释：** 反向解析记录对应的域名列表。 该字段为字符串数组，每个元素为一个反向解析记录的域名。 **约束限制：** 最大个数不超过10个。
        :type ptrdnames: list[str]
        :param description: **参数解释：** 对反向解析记录的描述。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type description: str
        :param ttl: **参数解释：** 反向解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **约束限制：** 不涉及。 **取值范围：** 1~2147483647。 **默认取值：** 不涉及。
        :type ttl: int
        """
        
        

        self._ptrdnames = None
        self._description = None
        self._ttl = None
        self.discriminator = None

        self.ptrdnames = ptrdnames
        if description is not None:
            self.description = description
        if ttl is not None:
            self.ttl = ttl

    @property
    def ptrdnames(self):
        r"""Gets the ptrdnames of this UpdatePtrRequestBody.

        **参数解释：** 反向解析记录对应的域名列表。 该字段为字符串数组，每个元素为一个反向解析记录的域名。 **约束限制：** 最大个数不超过10个。

        :return: The ptrdnames of this UpdatePtrRequestBody.
        :rtype: list[str]
        """
        return self._ptrdnames

    @ptrdnames.setter
    def ptrdnames(self, ptrdnames):
        r"""Sets the ptrdnames of this UpdatePtrRequestBody.

        **参数解释：** 反向解析记录对应的域名列表。 该字段为字符串数组，每个元素为一个反向解析记录的域名。 **约束限制：** 最大个数不超过10个。

        :param ptrdnames: The ptrdnames of this UpdatePtrRequestBody.
        :type ptrdnames: list[str]
        """
        self._ptrdnames = ptrdnames

    @property
    def description(self):
        r"""Gets the description of this UpdatePtrRequestBody.

        **参数解释：** 对反向解析记录的描述。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The description of this UpdatePtrRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdatePtrRequestBody.

        **参数解释：** 对反向解析记录的描述。 **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param description: The description of this UpdatePtrRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def ttl(self):
        r"""Gets the ttl of this UpdatePtrRequestBody.

        **参数解释：** 反向解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **约束限制：** 不涉及。 **取值范围：** 1~2147483647。 **默认取值：** 不涉及。

        :return: The ttl of this UpdatePtrRequestBody.
        :rtype: int
        """
        return self._ttl

    @ttl.setter
    def ttl(self, ttl):
        r"""Sets the ttl of this UpdatePtrRequestBody.

        **参数解释：** 反向解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **约束限制：** 不涉及。 **取值范围：** 1~2147483647。 **默认取值：** 不涉及。

        :param ttl: The ttl of this UpdatePtrRequestBody.
        :type ttl: int
        """
        self._ttl = ttl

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
        if not isinstance(other, UpdatePtrRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
