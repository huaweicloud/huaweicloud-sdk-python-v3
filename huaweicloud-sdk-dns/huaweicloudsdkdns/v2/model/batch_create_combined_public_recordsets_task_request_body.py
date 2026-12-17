# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchCreateCombinedPublicRecordsetsTaskRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'zone_names': 'list[str]',
        'recordset_name_prefixes': 'list[str]',
        'records': 'list[str]',
        'type': 'str',
        'line': 'str',
        'ttl': 'int'
    }

    attribute_map = {
        'zone_names': 'zone_names',
        'recordset_name_prefixes': 'recordset_name_prefixes',
        'records': 'records',
        'type': 'type',
        'line': 'line',
        'ttl': 'ttl'
    }

    def __init__(self, zone_names=None, recordset_name_prefixes=None, records=None, type=None, line=None, ttl=None):
        r"""BatchCreateCombinedPublicRecordsetsTaskRequestBody

        The model defined in huaweicloud sdk

        :param zone_names: **参数解释：** 托管该记录的域名。 该字段为字符串数组，每个元素为一个公网域名名称。 **约束限制：** 不涉及。
        :type zone_names: list[str]
        :param recordset_name_prefixes: **参数解释：** 主机记录。 该字段为字符串数组，每个元素为记录集名称的前缀，用于批量匹配以该前缀开头的记录集。 **约束限制：** 不涉及。
        :type recordset_name_prefixes: list[str]
        :param records: **参数解释：** 解析记录的值。不同类型解析记录对应的值的规则不同。 该字段为字符串数组，每个元素为一条解析记录值。 **约束限制：** 不涉及。
        :type records: list[str]
        :param type: **参数解释：** 记录集的类型。 **约束限制：** 不涉及。 **取值范围：** - A：将域名解析到指定的IPv4地址。 - AAAA：将域名解析到指定的IPv6地址。 - MX：指定域名对应的邮件服务器。 - CNAME：将域名解析到另一域名，或者多个域名映射到同一域名上。 - TXT：用于对域名进行标识和说明。 - SRV：用于记录某台服务器对外提供了哪些服务。 - NS：指定域名的权威DNS服务器。 - CAA：指定为域名颁发HTTPS证书的授权CA机构，仅支持公网域名解析。  **默认取值：** 不涉及。
        :type type: str
        :param line: **参数解释：** 解析线路ID[，获取线路ID请参见](tag:hws,hws_hk,hws_eu)[[获取线路ID](https://support.huaweicloud.com/api-dns/zh-cn_topic_0085546214.html)](tag:hws)[[获取线路ID](https://support.huaweicloud.com/intl/zh-cn/api-dns/zh-cn_topic_0085546214.html)](tag:hws_hk)[[获取线路ID](https://support.huaweicloud.com/eu/api-dns/en-us_topic_0085546214.html)](tag:hws_eu)[，也可通过查询自定义线路（ListCustomLine）或查询线路分组列表（ListLineGroups）接口获取](tag:hws,hws_hk,hws_eu)。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** default_view。
        :type line: str
        :param ttl: **参数解释：** 解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **约束限制：** 不涉及。 **取值范围：** 1~2147483647。 **默认取值：** 300
        :type ttl: int
        """
        
        

        self._zone_names = None
        self._recordset_name_prefixes = None
        self._records = None
        self._type = None
        self._line = None
        self._ttl = None
        self.discriminator = None

        self.zone_names = zone_names
        self.recordset_name_prefixes = recordset_name_prefixes
        self.records = records
        self.type = type
        if line is not None:
            self.line = line
        if ttl is not None:
            self.ttl = ttl

    @property
    def zone_names(self):
        r"""Gets the zone_names of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 托管该记录的域名。 该字段为字符串数组，每个元素为一个公网域名名称。 **约束限制：** 不涉及。

        :return: The zone_names of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :rtype: list[str]
        """
        return self._zone_names

    @zone_names.setter
    def zone_names(self, zone_names):
        r"""Sets the zone_names of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 托管该记录的域名。 该字段为字符串数组，每个元素为一个公网域名名称。 **约束限制：** 不涉及。

        :param zone_names: The zone_names of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :type zone_names: list[str]
        """
        self._zone_names = zone_names

    @property
    def recordset_name_prefixes(self):
        r"""Gets the recordset_name_prefixes of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 主机记录。 该字段为字符串数组，每个元素为记录集名称的前缀，用于批量匹配以该前缀开头的记录集。 **约束限制：** 不涉及。

        :return: The recordset_name_prefixes of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :rtype: list[str]
        """
        return self._recordset_name_prefixes

    @recordset_name_prefixes.setter
    def recordset_name_prefixes(self, recordset_name_prefixes):
        r"""Sets the recordset_name_prefixes of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 主机记录。 该字段为字符串数组，每个元素为记录集名称的前缀，用于批量匹配以该前缀开头的记录集。 **约束限制：** 不涉及。

        :param recordset_name_prefixes: The recordset_name_prefixes of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :type recordset_name_prefixes: list[str]
        """
        self._recordset_name_prefixes = recordset_name_prefixes

    @property
    def records(self):
        r"""Gets the records of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 解析记录的值。不同类型解析记录对应的值的规则不同。 该字段为字符串数组，每个元素为一条解析记录值。 **约束限制：** 不涉及。

        :return: The records of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :rtype: list[str]
        """
        return self._records

    @records.setter
    def records(self, records):
        r"""Sets the records of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 解析记录的值。不同类型解析记录对应的值的规则不同。 该字段为字符串数组，每个元素为一条解析记录值。 **约束限制：** 不涉及。

        :param records: The records of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :type records: list[str]
        """
        self._records = records

    @property
    def type(self):
        r"""Gets the type of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 记录集的类型。 **约束限制：** 不涉及。 **取值范围：** - A：将域名解析到指定的IPv4地址。 - AAAA：将域名解析到指定的IPv6地址。 - MX：指定域名对应的邮件服务器。 - CNAME：将域名解析到另一域名，或者多个域名映射到同一域名上。 - TXT：用于对域名进行标识和说明。 - SRV：用于记录某台服务器对外提供了哪些服务。 - NS：指定域名的权威DNS服务器。 - CAA：指定为域名颁发HTTPS证书的授权CA机构，仅支持公网域名解析。  **默认取值：** 不涉及。

        :return: The type of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 记录集的类型。 **约束限制：** 不涉及。 **取值范围：** - A：将域名解析到指定的IPv4地址。 - AAAA：将域名解析到指定的IPv6地址。 - MX：指定域名对应的邮件服务器。 - CNAME：将域名解析到另一域名，或者多个域名映射到同一域名上。 - TXT：用于对域名进行标识和说明。 - SRV：用于记录某台服务器对外提供了哪些服务。 - NS：指定域名的权威DNS服务器。 - CAA：指定为域名颁发HTTPS证书的授权CA机构，仅支持公网域名解析。  **默认取值：** 不涉及。

        :param type: The type of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :type type: str
        """
        self._type = type

    @property
    def line(self):
        r"""Gets the line of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 解析线路ID[，获取线路ID请参见](tag:hws,hws_hk,hws_eu)[[获取线路ID](https://support.huaweicloud.com/api-dns/zh-cn_topic_0085546214.html)](tag:hws)[[获取线路ID](https://support.huaweicloud.com/intl/zh-cn/api-dns/zh-cn_topic_0085546214.html)](tag:hws_hk)[[获取线路ID](https://support.huaweicloud.com/eu/api-dns/en-us_topic_0085546214.html)](tag:hws_eu)[，也可通过查询自定义线路（ListCustomLine）或查询线路分组列表（ListLineGroups）接口获取](tag:hws,hws_hk,hws_eu)。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** default_view。

        :return: The line of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :rtype: str
        """
        return self._line

    @line.setter
    def line(self, line):
        r"""Sets the line of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 解析线路ID[，获取线路ID请参见](tag:hws,hws_hk,hws_eu)[[获取线路ID](https://support.huaweicloud.com/api-dns/zh-cn_topic_0085546214.html)](tag:hws)[[获取线路ID](https://support.huaweicloud.com/intl/zh-cn/api-dns/zh-cn_topic_0085546214.html)](tag:hws_hk)[[获取线路ID](https://support.huaweicloud.com/eu/api-dns/en-us_topic_0085546214.html)](tag:hws_eu)[，也可通过查询自定义线路（ListCustomLine）或查询线路分组列表（ListLineGroups）接口获取](tag:hws,hws_hk,hws_eu)。  **约束限制：** 不涉及。 **取值范围：** 不涉及。 **默认取值：** default_view。

        :param line: The line of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :type line: str
        """
        self._line = line

    @property
    def ttl(self):
        r"""Gets the ttl of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **约束限制：** 不涉及。 **取值范围：** 1~2147483647。 **默认取值：** 300

        :return: The ttl of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
        :rtype: int
        """
        return self._ttl

    @ttl.setter
    def ttl(self, ttl):
        r"""Sets the ttl of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.

        **参数解释：** 解析记录在本地DNS服务器的缓存时间，缓存时间越长更新生效越慢，以秒为单位。 **约束限制：** 不涉及。 **取值范围：** 1~2147483647。 **默认取值：** 300

        :param ttl: The ttl of this BatchCreateCombinedPublicRecordsetsTaskRequestBody.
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
        if not isinstance(other, BatchCreateCombinedPublicRecordsetsTaskRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
