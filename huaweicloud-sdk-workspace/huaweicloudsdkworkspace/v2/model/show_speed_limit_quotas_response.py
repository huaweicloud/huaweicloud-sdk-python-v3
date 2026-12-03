# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowSpeedLimitQuotasResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'speed_limit_quotas': 'list[SpeedLimitQuotaItem]',
        'count': 'int'
    }

    attribute_map = {
        'speed_limit_quotas': 'speed_limit_quotas',
        'count': 'count'
    }

    def __init__(self, speed_limit_quotas=None, count=None):
        r"""ShowSpeedLimitQuotasResponse

        The model defined in huaweicloud sdk

        :param speed_limit_quotas: 限速配额列表。
        :type speed_limit_quotas: list[:class:`huaweicloudsdkworkspace.v2.SpeedLimitQuotaItem`]
        :param count: 总数
        :type count: int
        """
        
        super().__init__()

        self._speed_limit_quotas = None
        self._count = None
        self.discriminator = None

        if speed_limit_quotas is not None:
            self.speed_limit_quotas = speed_limit_quotas
        if count is not None:
            self.count = count

    @property
    def speed_limit_quotas(self):
        r"""Gets the speed_limit_quotas of this ShowSpeedLimitQuotasResponse.

        限速配额列表。

        :return: The speed_limit_quotas of this ShowSpeedLimitQuotasResponse.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.SpeedLimitQuotaItem`]
        """
        return self._speed_limit_quotas

    @speed_limit_quotas.setter
    def speed_limit_quotas(self, speed_limit_quotas):
        r"""Sets the speed_limit_quotas of this ShowSpeedLimitQuotasResponse.

        限速配额列表。

        :param speed_limit_quotas: The speed_limit_quotas of this ShowSpeedLimitQuotasResponse.
        :type speed_limit_quotas: list[:class:`huaweicloudsdkworkspace.v2.SpeedLimitQuotaItem`]
        """
        self._speed_limit_quotas = speed_limit_quotas

    @property
    def count(self):
        r"""Gets the count of this ShowSpeedLimitQuotasResponse.

        总数

        :return: The count of this ShowSpeedLimitQuotasResponse.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this ShowSpeedLimitQuotasResponse.

        总数

        :param count: The count of this ShowSpeedLimitQuotasResponse.
        :type count: int
        """
        self._count = count

    def to_dict(self):
        import warnings
        warnings.warn("ShowSpeedLimitQuotasResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowSpeedLimitQuotasResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
