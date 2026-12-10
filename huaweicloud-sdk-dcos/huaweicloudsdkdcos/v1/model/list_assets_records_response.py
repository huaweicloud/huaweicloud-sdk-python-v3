# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListAssetsRecordsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'records': 'list[AssetRecord]',
        'pagination': 'Pagination'
    }

    attribute_map = {
        'records': 'records',
        'pagination': 'pagination'
    }

    def __init__(self, records=None, pagination=None):
        r"""ListAssetsRecordsResponse

        The model defined in huaweicloud sdk

        :param records: 资产变更记录列表
        :type records: list[:class:`huaweicloudsdkdcos.v1.AssetRecord`]
        :param pagination: 
        :type pagination: :class:`huaweicloudsdkdcos.v1.Pagination`
        """
        
        super().__init__()

        self._records = None
        self._pagination = None
        self.discriminator = None

        if records is not None:
            self.records = records
        if pagination is not None:
            self.pagination = pagination

    @property
    def records(self):
        r"""Gets the records of this ListAssetsRecordsResponse.

        资产变更记录列表

        :return: The records of this ListAssetsRecordsResponse.
        :rtype: list[:class:`huaweicloudsdkdcos.v1.AssetRecord`]
        """
        return self._records

    @records.setter
    def records(self, records):
        r"""Sets the records of this ListAssetsRecordsResponse.

        资产变更记录列表

        :param records: The records of this ListAssetsRecordsResponse.
        :type records: list[:class:`huaweicloudsdkdcos.v1.AssetRecord`]
        """
        self._records = records

    @property
    def pagination(self):
        r"""Gets the pagination of this ListAssetsRecordsResponse.

        :return: The pagination of this ListAssetsRecordsResponse.
        :rtype: :class:`huaweicloudsdkdcos.v1.Pagination`
        """
        return self._pagination

    @pagination.setter
    def pagination(self, pagination):
        r"""Sets the pagination of this ListAssetsRecordsResponse.

        :param pagination: The pagination of this ListAssetsRecordsResponse.
        :type pagination: :class:`huaweicloudsdkdcos.v1.Pagination`
        """
        self._pagination = pagination

    def to_dict(self):
        import warnings
        warnings.warn("ListAssetsRecordsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListAssetsRecordsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
