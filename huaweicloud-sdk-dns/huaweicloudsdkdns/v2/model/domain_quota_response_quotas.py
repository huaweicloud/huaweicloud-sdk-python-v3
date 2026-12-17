# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class DomainQuotaResponseQuotas:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'quota_key': 'str',
        'quota_limit': 'int',
        'used': 'int',
        'unit': 'str'
    }

    attribute_map = {
        'quota_key': 'quota_key',
        'quota_limit': 'quota_limit',
        'used': 'used',
        'unit': 'unit'
    }

    def __init__(self, quota_key=None, quota_limit=None, used=None, unit=None):
        r"""DomainQuotaResponseQuotas

        The model defined in huaweicloud sdk

        :param quota_key: **参数解释：** 资源类型。 **取值范围：** - zone：公网域名配额 - private_zone：内网域名配额 - record_set：记录集配额 - url_record：显性/隐性URL记录集配额 - ptr_record：反向解析配额 - custom_line：自定义线路配额 - line_group：线路分组配额 - inbound_endpoint：入站终端节点配额 - outbound_endpoint：出站终端节点配额 - resolver_rule：转发规则配额
        :type quota_key: str
        :param quota_limit: **参数解释：** 资源配额的最大值。 **取值范围：** 不涉及。
        :type quota_limit: int
        :param used: **参数解释：** 配额已使用数量。 **取值范围：** 不涉及。
        :type used: int
        :param unit: **参数解释：** 配额统计单位，取固定值“count”。 **取值范围：** - count：配额统计单位。
        :type unit: str
        """
        
        

        self._quota_key = None
        self._quota_limit = None
        self._used = None
        self._unit = None
        self.discriminator = None

        self.quota_key = quota_key
        self.quota_limit = quota_limit
        self.used = used
        self.unit = unit

    @property
    def quota_key(self):
        r"""Gets the quota_key of this DomainQuotaResponseQuotas.

        **参数解释：** 资源类型。 **取值范围：** - zone：公网域名配额 - private_zone：内网域名配额 - record_set：记录集配额 - url_record：显性/隐性URL记录集配额 - ptr_record：反向解析配额 - custom_line：自定义线路配额 - line_group：线路分组配额 - inbound_endpoint：入站终端节点配额 - outbound_endpoint：出站终端节点配额 - resolver_rule：转发规则配额

        :return: The quota_key of this DomainQuotaResponseQuotas.
        :rtype: str
        """
        return self._quota_key

    @quota_key.setter
    def quota_key(self, quota_key):
        r"""Sets the quota_key of this DomainQuotaResponseQuotas.

        **参数解释：** 资源类型。 **取值范围：** - zone：公网域名配额 - private_zone：内网域名配额 - record_set：记录集配额 - url_record：显性/隐性URL记录集配额 - ptr_record：反向解析配额 - custom_line：自定义线路配额 - line_group：线路分组配额 - inbound_endpoint：入站终端节点配额 - outbound_endpoint：出站终端节点配额 - resolver_rule：转发规则配额

        :param quota_key: The quota_key of this DomainQuotaResponseQuotas.
        :type quota_key: str
        """
        self._quota_key = quota_key

    @property
    def quota_limit(self):
        r"""Gets the quota_limit of this DomainQuotaResponseQuotas.

        **参数解释：** 资源配额的最大值。 **取值范围：** 不涉及。

        :return: The quota_limit of this DomainQuotaResponseQuotas.
        :rtype: int
        """
        return self._quota_limit

    @quota_limit.setter
    def quota_limit(self, quota_limit):
        r"""Sets the quota_limit of this DomainQuotaResponseQuotas.

        **参数解释：** 资源配额的最大值。 **取值范围：** 不涉及。

        :param quota_limit: The quota_limit of this DomainQuotaResponseQuotas.
        :type quota_limit: int
        """
        self._quota_limit = quota_limit

    @property
    def used(self):
        r"""Gets the used of this DomainQuotaResponseQuotas.

        **参数解释：** 配额已使用数量。 **取值范围：** 不涉及。

        :return: The used of this DomainQuotaResponseQuotas.
        :rtype: int
        """
        return self._used

    @used.setter
    def used(self, used):
        r"""Sets the used of this DomainQuotaResponseQuotas.

        **参数解释：** 配额已使用数量。 **取值范围：** 不涉及。

        :param used: The used of this DomainQuotaResponseQuotas.
        :type used: int
        """
        self._used = used

    @property
    def unit(self):
        r"""Gets the unit of this DomainQuotaResponseQuotas.

        **参数解释：** 配额统计单位，取固定值“count”。 **取值范围：** - count：配额统计单位。

        :return: The unit of this DomainQuotaResponseQuotas.
        :rtype: str
        """
        return self._unit

    @unit.setter
    def unit(self, unit):
        r"""Sets the unit of this DomainQuotaResponseQuotas.

        **参数解释：** 配额统计单位，取固定值“count”。 **取值范围：** - count：配额统计单位。

        :param unit: The unit of this DomainQuotaResponseQuotas.
        :type unit: str
        """
        self._unit = unit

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
        if not isinstance(other, DomainQuotaResponseQuotas):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
