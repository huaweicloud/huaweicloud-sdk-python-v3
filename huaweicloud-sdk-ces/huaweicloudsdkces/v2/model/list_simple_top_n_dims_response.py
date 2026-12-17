# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListSimpleTopNDimsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'top': 'list[SimpleTopNDimItem]'
    }

    attribute_map = {
        'top': 'top'
    }

    def __init__(self, top=None):
        r"""ListSimpleTopNDimsResponse

        The model defined in huaweicloud sdk

        :param top: **参数解释**： TopN指标的维度信息。 
        :type top: list[:class:`huaweicloudsdkces.v2.SimpleTopNDimItem`]
        """
        
        super().__init__()

        self._top = None
        self.discriminator = None

        if top is not None:
            self.top = top

    @property
    def top(self):
        r"""Gets the top of this ListSimpleTopNDimsResponse.

        **参数解释**： TopN指标的维度信息。 

        :return: The top of this ListSimpleTopNDimsResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.SimpleTopNDimItem`]
        """
        return self._top

    @top.setter
    def top(self, top):
        r"""Sets the top of this ListSimpleTopNDimsResponse.

        **参数解释**： TopN指标的维度信息。 

        :param top: The top of this ListSimpleTopNDimsResponse.
        :type top: list[:class:`huaweicloudsdkces.v2.SimpleTopNDimItem`]
        """
        self._top = top

    def to_dict(self):
        import warnings
        warnings.warn("ListSimpleTopNDimsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListSimpleTopNDimsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
