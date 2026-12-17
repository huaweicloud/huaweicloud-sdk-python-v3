# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListNameServersRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'region': 'str'
    }

    attribute_map = {
        'type': 'type',
        'region': 'region'
    }

    def __init__(self, type=None, region=None):
        r"""ListNameServersRequest

        The model defined in huaweicloud sdk

        :param type: **参数解释：** 待查询名称服务器的类型。 搜索模式精确搜索。 为空时表示查询所有类型的名称服务器。 **约束限制：** 不涉及。 **取值范围：** - public：查询公网的名称服务器。 - private：查询内网的名称服务器。  **默认取值：** 不涉及。
        :type type: str
        :param region: **参数解释：** 待查询的region ID。 获取方式：通过查询区域列表接口或参见地区和终端节点获取。 搜索模式精确搜索。 **约束限制：** 当查询公网的名称服务器时，此处不填。 **取值范围：** 不涉及。 **默认取值：** 不涉及。
        :type region: str
        """
        
        

        self._type = None
        self._region = None
        self.discriminator = None

        if type is not None:
            self.type = type
        if region is not None:
            self.region = region

    @property
    def type(self):
        r"""Gets the type of this ListNameServersRequest.

        **参数解释：** 待查询名称服务器的类型。 搜索模式精确搜索。 为空时表示查询所有类型的名称服务器。 **约束限制：** 不涉及。 **取值范围：** - public：查询公网的名称服务器。 - private：查询内网的名称服务器。  **默认取值：** 不涉及。

        :return: The type of this ListNameServersRequest.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ListNameServersRequest.

        **参数解释：** 待查询名称服务器的类型。 搜索模式精确搜索。 为空时表示查询所有类型的名称服务器。 **约束限制：** 不涉及。 **取值范围：** - public：查询公网的名称服务器。 - private：查询内网的名称服务器。  **默认取值：** 不涉及。

        :param type: The type of this ListNameServersRequest.
        :type type: str
        """
        self._type = type

    @property
    def region(self):
        r"""Gets the region of this ListNameServersRequest.

        **参数解释：** 待查询的region ID。 获取方式：通过查询区域列表接口或参见地区和终端节点获取。 搜索模式精确搜索。 **约束限制：** 当查询公网的名称服务器时，此处不填。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :return: The region of this ListNameServersRequest.
        :rtype: str
        """
        return self._region

    @region.setter
    def region(self, region):
        r"""Sets the region of this ListNameServersRequest.

        **参数解释：** 待查询的region ID。 获取方式：通过查询区域列表接口或参见地区和终端节点获取。 搜索模式精确搜索。 **约束限制：** 当查询公网的名称服务器时，此处不填。 **取值范围：** 不涉及。 **默认取值：** 不涉及。

        :param region: The region of this ListNameServersRequest.
        :type region: str
        """
        self._region = region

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
        if not isinstance(other, ListNameServersRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
