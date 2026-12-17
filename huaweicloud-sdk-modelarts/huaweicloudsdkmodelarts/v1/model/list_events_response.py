# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListEventsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'api_version': 'str',
        'kind': 'str',
        'metadata': 'EventListMeta',
        'items': 'list[EventModel]',
        'total': 'int'
    }

    attribute_map = {
        'api_version': 'apiVersion',
        'kind': 'kind',
        'metadata': 'metadata',
        'items': 'items',
        'total': 'total'
    }

    def __init__(self, api_version=None, kind=None, metadata=None, items=None, total=None):
        r"""ListEventsResponse

        The model defined in huaweicloud sdk

        :param api_version: **参数描述**：API版本。 **取值范围**：可选值如下： - v1
        :type api_version: str
        :param kind: **参数描述**：资源类型。 **取值范围**：可选值如下： - EventList：事件列表
        :type kind: str
        :param metadata: 
        :type metadata: :class:`huaweicloudsdkmodelarts.v1.EventListMeta`
        :param items: **参数描述**：事件列表。
        :type items: list[:class:`huaweicloudsdkmodelarts.v1.EventModel`]
        :param total: **参数解释**：总事件条数。 **取值范围**：不涉及。
        :type total: int
        """
        
        super().__init__()

        self._api_version = None
        self._kind = None
        self._metadata = None
        self._items = None
        self._total = None
        self.discriminator = None

        if api_version is not None:
            self.api_version = api_version
        if kind is not None:
            self.kind = kind
        if metadata is not None:
            self.metadata = metadata
        if items is not None:
            self.items = items
        if total is not None:
            self.total = total

    @property
    def api_version(self):
        r"""Gets the api_version of this ListEventsResponse.

        **参数描述**：API版本。 **取值范围**：可选值如下： - v1

        :return: The api_version of this ListEventsResponse.
        :rtype: str
        """
        return self._api_version

    @api_version.setter
    def api_version(self, api_version):
        r"""Sets the api_version of this ListEventsResponse.

        **参数描述**：API版本。 **取值范围**：可选值如下： - v1

        :param api_version: The api_version of this ListEventsResponse.
        :type api_version: str
        """
        self._api_version = api_version

    @property
    def kind(self):
        r"""Gets the kind of this ListEventsResponse.

        **参数描述**：资源类型。 **取值范围**：可选值如下： - EventList：事件列表

        :return: The kind of this ListEventsResponse.
        :rtype: str
        """
        return self._kind

    @kind.setter
    def kind(self, kind):
        r"""Sets the kind of this ListEventsResponse.

        **参数描述**：资源类型。 **取值范围**：可选值如下： - EventList：事件列表

        :param kind: The kind of this ListEventsResponse.
        :type kind: str
        """
        self._kind = kind

    @property
    def metadata(self):
        r"""Gets the metadata of this ListEventsResponse.

        :return: The metadata of this ListEventsResponse.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.EventListMeta`
        """
        return self._metadata

    @metadata.setter
    def metadata(self, metadata):
        r"""Sets the metadata of this ListEventsResponse.

        :param metadata: The metadata of this ListEventsResponse.
        :type metadata: :class:`huaweicloudsdkmodelarts.v1.EventListMeta`
        """
        self._metadata = metadata

    @property
    def items(self):
        r"""Gets the items of this ListEventsResponse.

        **参数描述**：事件列表。

        :return: The items of this ListEventsResponse.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.EventModel`]
        """
        return self._items

    @items.setter
    def items(self, items):
        r"""Sets the items of this ListEventsResponse.

        **参数描述**：事件列表。

        :param items: The items of this ListEventsResponse.
        :type items: list[:class:`huaweicloudsdkmodelarts.v1.EventModel`]
        """
        self._items = items

    @property
    def total(self):
        r"""Gets the total of this ListEventsResponse.

        **参数解释**：总事件条数。 **取值范围**：不涉及。

        :return: The total of this ListEventsResponse.
        :rtype: int
        """
        return self._total

    @total.setter
    def total(self, total):
        r"""Sets the total of this ListEventsResponse.

        **参数解释**：总事件条数。 **取值范围**：不涉及。

        :param total: The total of this ListEventsResponse.
        :type total: int
        """
        self._total = total

    def to_dict(self):
        import warnings
        warnings.warn("ListEventsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListEventsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
