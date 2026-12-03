# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListSoftwareResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'page_info': 'PageInfo',
        'software': 'list[Software]'
    }

    attribute_map = {
        'page_info': 'page_info',
        'software': 'software'
    }

    def __init__(self, page_info=None, software=None):
        r"""ListSoftwareResponse

        The model defined in huaweicloud sdk

        :param page_info: 
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        :param software: **参数解释**: 软件列表。 **取值范围**: 不涉及。 
        :type software: list[:class:`huaweicloudsdkaics.v2.Software`]
        """
        
        super().__init__()

        self._page_info = None
        self._software = None
        self.discriminator = None

        if page_info is not None:
            self.page_info = page_info
        if software is not None:
            self.software = software

    @property
    def page_info(self):
        r"""Gets the page_info of this ListSoftwareResponse.

        :return: The page_info of this ListSoftwareResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListSoftwareResponse.

        :param page_info: The page_info of this ListSoftwareResponse.
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        self._page_info = page_info

    @property
    def software(self):
        r"""Gets the software of this ListSoftwareResponse.

        **参数解释**: 软件列表。 **取值范围**: 不涉及。 

        :return: The software of this ListSoftwareResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Software`]
        """
        return self._software

    @software.setter
    def software(self, software):
        r"""Sets the software of this ListSoftwareResponse.

        **参数解释**: 软件列表。 **取值范围**: 不涉及。 

        :param software: The software of this ListSoftwareResponse.
        :type software: list[:class:`huaweicloudsdkaics.v2.Software`]
        """
        self._software = software

    def to_dict(self):
        import warnings
        warnings.warn("ListSoftwareResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListSoftwareResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
