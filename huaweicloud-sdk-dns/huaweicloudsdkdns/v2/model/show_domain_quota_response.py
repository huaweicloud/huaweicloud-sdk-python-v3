# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowDomainQuotaResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'quotas': 'list[DomainQuotaResponseQuotas]'
    }

    attribute_map = {
        'quotas': 'quotas'
    }

    def __init__(self, quotas=None):
        r"""ShowDomainQuotaResponse

        The model defined in huaweicloud sdk

        :param quotas: **参数解释：** 配额项数据。 该字段为数组，每个元素包含资源类型、配额上限及已使用数量。
        :type quotas: list[:class:`huaweicloudsdkdns.v2.DomainQuotaResponseQuotas`]
        """
        
        super().__init__()

        self._quotas = None
        self.discriminator = None

        if quotas is not None:
            self.quotas = quotas

    @property
    def quotas(self):
        r"""Gets the quotas of this ShowDomainQuotaResponse.

        **参数解释：** 配额项数据。 该字段为数组，每个元素包含资源类型、配额上限及已使用数量。

        :return: The quotas of this ShowDomainQuotaResponse.
        :rtype: list[:class:`huaweicloudsdkdns.v2.DomainQuotaResponseQuotas`]
        """
        return self._quotas

    @quotas.setter
    def quotas(self, quotas):
        r"""Sets the quotas of this ShowDomainQuotaResponse.

        **参数解释：** 配额项数据。 该字段为数组，每个元素包含资源类型、配额上限及已使用数量。

        :param quotas: The quotas of this ShowDomainQuotaResponse.
        :type quotas: list[:class:`huaweicloudsdkdns.v2.DomainQuotaResponseQuotas`]
        """
        self._quotas = quotas

    def to_dict(self):
        import warnings
        warnings.warn("ShowDomainQuotaResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowDomainQuotaResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
