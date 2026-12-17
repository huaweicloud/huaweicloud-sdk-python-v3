# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NameServersResp:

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
        'region': 'str',
        'ns_records': 'list[NsRecords]'
    }

    attribute_map = {
        'type': 'type',
        'region': 'region',
        'ns_records': 'ns_records'
    }

    def __init__(self, type=None, region=None, ns_records=None):
        r"""NameServersResp

        The model defined in huaweicloud sdk

        :param type: **参数解释：** 待查询名称服务器的类型。如果为空，表示查询所有类型的名称服务器。 **取值范围：** - public：表示查询公网的名称服务器。 - private：表示查询内网的名称服务器。
        :type type: str
        :param region: **参数解释：** 待查询的region ID。当查询公网的名称服务器时，此处不填。 **取值范围：** 不涉及。
        :type region: str
        :param ns_records: **参数解释：** 名称服务器列表。 该字段为数组，每个元素包含主机记录与DNS名称服务器地址，用于子域名委派解析。
        :type ns_records: list[:class:`huaweicloudsdkdns.v2.NsRecords`]
        """
        
        

        self._type = None
        self._region = None
        self._ns_records = None
        self.discriminator = None

        if type is not None:
            self.type = type
        if region is not None:
            self.region = region
        if ns_records is not None:
            self.ns_records = ns_records

    @property
    def type(self):
        r"""Gets the type of this NameServersResp.

        **参数解释：** 待查询名称服务器的类型。如果为空，表示查询所有类型的名称服务器。 **取值范围：** - public：表示查询公网的名称服务器。 - private：表示查询内网的名称服务器。

        :return: The type of this NameServersResp.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this NameServersResp.

        **参数解释：** 待查询名称服务器的类型。如果为空，表示查询所有类型的名称服务器。 **取值范围：** - public：表示查询公网的名称服务器。 - private：表示查询内网的名称服务器。

        :param type: The type of this NameServersResp.
        :type type: str
        """
        self._type = type

    @property
    def region(self):
        r"""Gets the region of this NameServersResp.

        **参数解释：** 待查询的region ID。当查询公网的名称服务器时，此处不填。 **取值范围：** 不涉及。

        :return: The region of this NameServersResp.
        :rtype: str
        """
        return self._region

    @region.setter
    def region(self, region):
        r"""Sets the region of this NameServersResp.

        **参数解释：** 待查询的region ID。当查询公网的名称服务器时，此处不填。 **取值范围：** 不涉及。

        :param region: The region of this NameServersResp.
        :type region: str
        """
        self._region = region

    @property
    def ns_records(self):
        r"""Gets the ns_records of this NameServersResp.

        **参数解释：** 名称服务器列表。 该字段为数组，每个元素包含主机记录与DNS名称服务器地址，用于子域名委派解析。

        :return: The ns_records of this NameServersResp.
        :rtype: list[:class:`huaweicloudsdkdns.v2.NsRecords`]
        """
        return self._ns_records

    @ns_records.setter
    def ns_records(self, ns_records):
        r"""Sets the ns_records of this NameServersResp.

        **参数解释：** 名称服务器列表。 该字段为数组，每个元素包含主机记录与DNS名称服务器地址，用于子域名委派解析。

        :param ns_records: The ns_records of this NameServersResp.
        :type ns_records: list[:class:`huaweicloudsdkdns.v2.NsRecords`]
        """
        self._ns_records = ns_records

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
        if not isinstance(other, NameServersResp):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
