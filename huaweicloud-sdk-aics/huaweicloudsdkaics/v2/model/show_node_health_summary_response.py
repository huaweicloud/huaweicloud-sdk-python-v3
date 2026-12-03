# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowNodeHealthSummaryResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'health_summary': 'ShowNodeHealthSummaryResponseBodyHealthSummary'
    }

    attribute_map = {
        'health_summary': 'health_summary'
    }

    def __init__(self, health_summary=None):
        r"""ShowNodeHealthSummaryResponse

        The model defined in huaweicloud sdk

        :param health_summary: 
        :type health_summary: :class:`huaweicloudsdkaics.v2.ShowNodeHealthSummaryResponseBodyHealthSummary`
        """
        
        super().__init__()

        self._health_summary = None
        self.discriminator = None

        if health_summary is not None:
            self.health_summary = health_summary

    @property
    def health_summary(self):
        r"""Gets the health_summary of this ShowNodeHealthSummaryResponse.

        :return: The health_summary of this ShowNodeHealthSummaryResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.ShowNodeHealthSummaryResponseBodyHealthSummary`
        """
        return self._health_summary

    @health_summary.setter
    def health_summary(self, health_summary):
        r"""Sets the health_summary of this ShowNodeHealthSummaryResponse.

        :param health_summary: The health_summary of this ShowNodeHealthSummaryResponse.
        :type health_summary: :class:`huaweicloudsdkaics.v2.ShowNodeHealthSummaryResponseBodyHealthSummary`
        """
        self._health_summary = health_summary

    def to_dict(self):
        import warnings
        warnings.warn("ShowNodeHealthSummaryResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowNodeHealthSummaryResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
