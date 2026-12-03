# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCustomVersionConfigReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'custom_release_note': 'str',
        'version_download_url': 'str'
    }

    attribute_map = {
        'custom_release_note': 'custom_release_note',
        'version_download_url': 'version_download_url'
    }

    def __init__(self, custom_release_note=None, version_download_url=None):
        r"""UpdateCustomVersionConfigReq

        The model defined in huaweicloud sdk

        :param custom_release_note: 自定义描述
        :type custom_release_note: str
        :param version_download_url: 版本下载地址
        :type version_download_url: str
        """
        
        

        self._custom_release_note = None
        self._version_download_url = None
        self.discriminator = None

        self.custom_release_note = custom_release_note
        if version_download_url is not None:
            self.version_download_url = version_download_url

    @property
    def custom_release_note(self):
        r"""Gets the custom_release_note of this UpdateCustomVersionConfigReq.

        自定义描述

        :return: The custom_release_note of this UpdateCustomVersionConfigReq.
        :rtype: str
        """
        return self._custom_release_note

    @custom_release_note.setter
    def custom_release_note(self, custom_release_note):
        r"""Sets the custom_release_note of this UpdateCustomVersionConfigReq.

        自定义描述

        :param custom_release_note: The custom_release_note of this UpdateCustomVersionConfigReq.
        :type custom_release_note: str
        """
        self._custom_release_note = custom_release_note

    @property
    def version_download_url(self):
        r"""Gets the version_download_url of this UpdateCustomVersionConfigReq.

        版本下载地址

        :return: The version_download_url of this UpdateCustomVersionConfigReq.
        :rtype: str
        """
        return self._version_download_url

    @version_download_url.setter
    def version_download_url(self, version_download_url):
        r"""Sets the version_download_url of this UpdateCustomVersionConfigReq.

        版本下载地址

        :param version_download_url: The version_download_url of this UpdateCustomVersionConfigReq.
        :type version_download_url: str
        """
        self._version_download_url = version_download_url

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
        if not isinstance(other, UpdateCustomVersionConfigReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
