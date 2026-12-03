# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListClientVersionStatisticsReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'client_version_filters': 'list[ClientVersionOsType]'
    }

    attribute_map = {
        'client_version_filters': 'client_version_filters'
    }

    def __init__(self, client_version_filters=None):
        r"""ListClientVersionStatisticsReq

        The model defined in huaweicloud sdk

        :param client_version_filters: 客户端版本号与操作系统类型组合列表。
        :type client_version_filters: list[:class:`huaweicloudsdkworkspace.v2.ClientVersionOsType`]
        """
        
        

        self._client_version_filters = None
        self.discriminator = None

        self.client_version_filters = client_version_filters

    @property
    def client_version_filters(self):
        r"""Gets the client_version_filters of this ListClientVersionStatisticsReq.

        客户端版本号与操作系统类型组合列表。

        :return: The client_version_filters of this ListClientVersionStatisticsReq.
        :rtype: list[:class:`huaweicloudsdkworkspace.v2.ClientVersionOsType`]
        """
        return self._client_version_filters

    @client_version_filters.setter
    def client_version_filters(self, client_version_filters):
        r"""Sets the client_version_filters of this ListClientVersionStatisticsReq.

        客户端版本号与操作系统类型组合列表。

        :param client_version_filters: The client_version_filters of this ListClientVersionStatisticsReq.
        :type client_version_filters: list[:class:`huaweicloudsdkworkspace.v2.ClientVersionOsType`]
        """
        self._client_version_filters = client_version_filters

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
        if not isinstance(other, ListClientVersionStatisticsReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
