# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ExportImagesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'os_type': 'str',
        'os_version': 'str',
        'image_type': 'str',
        'business_type': 'str',
        'platform': 'str',
        'architecture': 'str',
        'package_type': 'str',
        'name': 'str',
        'id': 'str',
        'image_group_id': 'str',
        'image_ids': 'str',
        'status': 'str',
        'enterprise_project_id': 'str',
        'period_type': 'int',
        'is_gpu': 'bool',
        'support_gpu_type': 'str',
        'is_vdi': 'bool',
        'product_id': 'str',
        'product_code': 'str',
        'flavor_id': 'str',
        'limit': 'int',
        'offset': 'int',
        'agent_version': 'str',
        'sort_field': 'str',
        'sort_type': 'str',
        'language': 'str'
    }

    attribute_map = {
        'os_type': 'os_type',
        'os_version': 'os_version',
        'image_type': 'image_type',
        'business_type': 'business_type',
        'platform': 'platform',
        'architecture': 'architecture',
        'package_type': 'package_type',
        'name': 'name',
        'id': 'id',
        'image_group_id': 'image_group_id',
        'image_ids': 'image_ids',
        'status': 'status',
        'enterprise_project_id': 'enterprise_project_id',
        'period_type': 'period_type',
        'is_gpu': 'is_gpu',
        'support_gpu_type': 'support_gpu_type',
        'is_vdi': 'is_vdi',
        'product_id': 'product_id',
        'product_code': 'product_code',
        'flavor_id': 'flavor_id',
        'limit': 'limit',
        'offset': 'offset',
        'agent_version': 'agent_version',
        'sort_field': 'sort_field',
        'sort_type': 'sort_type',
        'language': 'language'
    }

    def __init__(self, os_type=None, os_version=None, image_type=None, business_type=None, platform=None, architecture=None, package_type=None, name=None, id=None, image_group_id=None, image_ids=None, status=None, enterprise_project_id=None, period_type=None, is_gpu=None, support_gpu_type=None, is_vdi=None, product_id=None, product_code=None, flavor_id=None, limit=None, offset=None, agent_version=None, sort_field=None, sort_type=None, language=None):
        r"""ExportImagesRequest

        The model defined in huaweicloud sdk

        :param os_type: 产品镜像的操作系统类型，如Windows。
        :type os_type: str
        :param os_version: 产品镜像的操作系统版本，如Windows 11。
        :type os_version: str
        :param image_type: 镜像类型。 -public  公共镜像 -private  私有镜像
        :type image_type: str
        :param business_type: 镜像用途。 -CloudApps 云应用 -Desktop  云桌面 -Both  云应用和云桌面
        :type business_type: str
        :param platform: 镜像系统类型,如Windows。
        :type platform: str
        :param architecture: 镜像架构：x86。
        :type architecture: str
        :param package_type: 套餐系列。
        :type package_type: str
        :param name: 镜像名称。
        :type name: str
        :param id: 镜像Id。
        :type id: str
        :param image_group_id: 镜像组ID。
        :type image_group_id: str
        :param image_ids: 镜像id列表。
        :type image_ids: str
        :param status: 镜像状态。
        :type status: str
        :param enterprise_project_id: 企业项目。
        :type enterprise_project_id: str
        :param period_type: 周期类型。
        :type period_type: int
        :param is_gpu: 是否是GPU类型的规格。
        :type is_gpu: bool
        :param support_gpu_type: 支持的GPU类型。
        :type support_gpu_type: str
        :param is_vdi: 是否为vdi模式。
        :type is_vdi: bool
        :param product_id: 市场镜像的产品id。
        :type product_id: str
        :param product_code: 市场镜像的产品code。
        :type product_code: str
        :param flavor_id: 规格ID。
        :type flavor_id: str
        :param limit: 每页数量，范围0-100，默认100。
        :type limit: int
        :param offset: 偏移量,默认0。
        :type offset: int
        :param agent_version: Agent版本，支持按照Agent版本筛选镜像。
        :type agent_version: str
        :param sort_field: 用于排序，表示按照哪个字段排序。取值为镜像属性name、created_at字段，默认为name。
        :type sort_field: str
        :param sort_type: 用于排序，表示升序还是降序，取值为asc和desc。与sort_field一起组合使用，默认为升序asc。
        :type sort_type: str
        :param language: 语言类型。 * &#x60;zh-cn&#x60; - 中文 * &#x60;en-us&#x60; - 英文
        :type language: str
        """
        
        

        self._os_type = None
        self._os_version = None
        self._image_type = None
        self._business_type = None
        self._platform = None
        self._architecture = None
        self._package_type = None
        self._name = None
        self._id = None
        self._image_group_id = None
        self._image_ids = None
        self._status = None
        self._enterprise_project_id = None
        self._period_type = None
        self._is_gpu = None
        self._support_gpu_type = None
        self._is_vdi = None
        self._product_id = None
        self._product_code = None
        self._flavor_id = None
        self._limit = None
        self._offset = None
        self._agent_version = None
        self._sort_field = None
        self._sort_type = None
        self._language = None
        self.discriminator = None

        if os_type is not None:
            self.os_type = os_type
        if os_version is not None:
            self.os_version = os_version
        self.image_type = image_type
        if business_type is not None:
            self.business_type = business_type
        if platform is not None:
            self.platform = platform
        if architecture is not None:
            self.architecture = architecture
        if package_type is not None:
            self.package_type = package_type
        if name is not None:
            self.name = name
        if id is not None:
            self.id = id
        if image_group_id is not None:
            self.image_group_id = image_group_id
        if image_ids is not None:
            self.image_ids = image_ids
        if status is not None:
            self.status = status
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if period_type is not None:
            self.period_type = period_type
        if is_gpu is not None:
            self.is_gpu = is_gpu
        if support_gpu_type is not None:
            self.support_gpu_type = support_gpu_type
        if is_vdi is not None:
            self.is_vdi = is_vdi
        if product_id is not None:
            self.product_id = product_id
        if product_code is not None:
            self.product_code = product_code
        if flavor_id is not None:
            self.flavor_id = flavor_id
        if limit is not None:
            self.limit = limit
        if offset is not None:
            self.offset = offset
        if agent_version is not None:
            self.agent_version = agent_version
        if sort_field is not None:
            self.sort_field = sort_field
        if sort_type is not None:
            self.sort_type = sort_type
        if language is not None:
            self.language = language

    @property
    def os_type(self):
        r"""Gets the os_type of this ExportImagesRequest.

        产品镜像的操作系统类型，如Windows。

        :return: The os_type of this ExportImagesRequest.
        :rtype: str
        """
        return self._os_type

    @os_type.setter
    def os_type(self, os_type):
        r"""Sets the os_type of this ExportImagesRequest.

        产品镜像的操作系统类型，如Windows。

        :param os_type: The os_type of this ExportImagesRequest.
        :type os_type: str
        """
        self._os_type = os_type

    @property
    def os_version(self):
        r"""Gets the os_version of this ExportImagesRequest.

        产品镜像的操作系统版本，如Windows 11。

        :return: The os_version of this ExportImagesRequest.
        :rtype: str
        """
        return self._os_version

    @os_version.setter
    def os_version(self, os_version):
        r"""Sets the os_version of this ExportImagesRequest.

        产品镜像的操作系统版本，如Windows 11。

        :param os_version: The os_version of this ExportImagesRequest.
        :type os_version: str
        """
        self._os_version = os_version

    @property
    def image_type(self):
        r"""Gets the image_type of this ExportImagesRequest.

        镜像类型。 -public  公共镜像 -private  私有镜像

        :return: The image_type of this ExportImagesRequest.
        :rtype: str
        """
        return self._image_type

    @image_type.setter
    def image_type(self, image_type):
        r"""Sets the image_type of this ExportImagesRequest.

        镜像类型。 -public  公共镜像 -private  私有镜像

        :param image_type: The image_type of this ExportImagesRequest.
        :type image_type: str
        """
        self._image_type = image_type

    @property
    def business_type(self):
        r"""Gets the business_type of this ExportImagesRequest.

        镜像用途。 -CloudApps 云应用 -Desktop  云桌面 -Both  云应用和云桌面

        :return: The business_type of this ExportImagesRequest.
        :rtype: str
        """
        return self._business_type

    @business_type.setter
    def business_type(self, business_type):
        r"""Sets the business_type of this ExportImagesRequest.

        镜像用途。 -CloudApps 云应用 -Desktop  云桌面 -Both  云应用和云桌面

        :param business_type: The business_type of this ExportImagesRequest.
        :type business_type: str
        """
        self._business_type = business_type

    @property
    def platform(self):
        r"""Gets the platform of this ExportImagesRequest.

        镜像系统类型,如Windows。

        :return: The platform of this ExportImagesRequest.
        :rtype: str
        """
        return self._platform

    @platform.setter
    def platform(self, platform):
        r"""Sets the platform of this ExportImagesRequest.

        镜像系统类型,如Windows。

        :param platform: The platform of this ExportImagesRequest.
        :type platform: str
        """
        self._platform = platform

    @property
    def architecture(self):
        r"""Gets the architecture of this ExportImagesRequest.

        镜像架构：x86。

        :return: The architecture of this ExportImagesRequest.
        :rtype: str
        """
        return self._architecture

    @architecture.setter
    def architecture(self, architecture):
        r"""Sets the architecture of this ExportImagesRequest.

        镜像架构：x86。

        :param architecture: The architecture of this ExportImagesRequest.
        :type architecture: str
        """
        self._architecture = architecture

    @property
    def package_type(self):
        r"""Gets the package_type of this ExportImagesRequest.

        套餐系列。

        :return: The package_type of this ExportImagesRequest.
        :rtype: str
        """
        return self._package_type

    @package_type.setter
    def package_type(self, package_type):
        r"""Sets the package_type of this ExportImagesRequest.

        套餐系列。

        :param package_type: The package_type of this ExportImagesRequest.
        :type package_type: str
        """
        self._package_type = package_type

    @property
    def name(self):
        r"""Gets the name of this ExportImagesRequest.

        镜像名称。

        :return: The name of this ExportImagesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ExportImagesRequest.

        镜像名称。

        :param name: The name of this ExportImagesRequest.
        :type name: str
        """
        self._name = name

    @property
    def id(self):
        r"""Gets the id of this ExportImagesRequest.

        镜像Id。

        :return: The id of this ExportImagesRequest.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ExportImagesRequest.

        镜像Id。

        :param id: The id of this ExportImagesRequest.
        :type id: str
        """
        self._id = id

    @property
    def image_group_id(self):
        r"""Gets the image_group_id of this ExportImagesRequest.

        镜像组ID。

        :return: The image_group_id of this ExportImagesRequest.
        :rtype: str
        """
        return self._image_group_id

    @image_group_id.setter
    def image_group_id(self, image_group_id):
        r"""Sets the image_group_id of this ExportImagesRequest.

        镜像组ID。

        :param image_group_id: The image_group_id of this ExportImagesRequest.
        :type image_group_id: str
        """
        self._image_group_id = image_group_id

    @property
    def image_ids(self):
        r"""Gets the image_ids of this ExportImagesRequest.

        镜像id列表。

        :return: The image_ids of this ExportImagesRequest.
        :rtype: str
        """
        return self._image_ids

    @image_ids.setter
    def image_ids(self, image_ids):
        r"""Sets the image_ids of this ExportImagesRequest.

        镜像id列表。

        :param image_ids: The image_ids of this ExportImagesRequest.
        :type image_ids: str
        """
        self._image_ids = image_ids

    @property
    def status(self):
        r"""Gets the status of this ExportImagesRequest.

        镜像状态。

        :return: The status of this ExportImagesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ExportImagesRequest.

        镜像状态。

        :param status: The status of this ExportImagesRequest.
        :type status: str
        """
        self._status = status

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this ExportImagesRequest.

        企业项目。

        :return: The enterprise_project_id of this ExportImagesRequest.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this ExportImagesRequest.

        企业项目。

        :param enterprise_project_id: The enterprise_project_id of this ExportImagesRequest.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def period_type(self):
        r"""Gets the period_type of this ExportImagesRequest.

        周期类型。

        :return: The period_type of this ExportImagesRequest.
        :rtype: int
        """
        return self._period_type

    @period_type.setter
    def period_type(self, period_type):
        r"""Sets the period_type of this ExportImagesRequest.

        周期类型。

        :param period_type: The period_type of this ExportImagesRequest.
        :type period_type: int
        """
        self._period_type = period_type

    @property
    def is_gpu(self):
        r"""Gets the is_gpu of this ExportImagesRequest.

        是否是GPU类型的规格。

        :return: The is_gpu of this ExportImagesRequest.
        :rtype: bool
        """
        return self._is_gpu

    @is_gpu.setter
    def is_gpu(self, is_gpu):
        r"""Sets the is_gpu of this ExportImagesRequest.

        是否是GPU类型的规格。

        :param is_gpu: The is_gpu of this ExportImagesRequest.
        :type is_gpu: bool
        """
        self._is_gpu = is_gpu

    @property
    def support_gpu_type(self):
        r"""Gets the support_gpu_type of this ExportImagesRequest.

        支持的GPU类型。

        :return: The support_gpu_type of this ExportImagesRequest.
        :rtype: str
        """
        return self._support_gpu_type

    @support_gpu_type.setter
    def support_gpu_type(self, support_gpu_type):
        r"""Sets the support_gpu_type of this ExportImagesRequest.

        支持的GPU类型。

        :param support_gpu_type: The support_gpu_type of this ExportImagesRequest.
        :type support_gpu_type: str
        """
        self._support_gpu_type = support_gpu_type

    @property
    def is_vdi(self):
        r"""Gets the is_vdi of this ExportImagesRequest.

        是否为vdi模式。

        :return: The is_vdi of this ExportImagesRequest.
        :rtype: bool
        """
        return self._is_vdi

    @is_vdi.setter
    def is_vdi(self, is_vdi):
        r"""Sets the is_vdi of this ExportImagesRequest.

        是否为vdi模式。

        :param is_vdi: The is_vdi of this ExportImagesRequest.
        :type is_vdi: bool
        """
        self._is_vdi = is_vdi

    @property
    def product_id(self):
        r"""Gets the product_id of this ExportImagesRequest.

        市场镜像的产品id。

        :return: The product_id of this ExportImagesRequest.
        :rtype: str
        """
        return self._product_id

    @product_id.setter
    def product_id(self, product_id):
        r"""Sets the product_id of this ExportImagesRequest.

        市场镜像的产品id。

        :param product_id: The product_id of this ExportImagesRequest.
        :type product_id: str
        """
        self._product_id = product_id

    @property
    def product_code(self):
        r"""Gets the product_code of this ExportImagesRequest.

        市场镜像的产品code。

        :return: The product_code of this ExportImagesRequest.
        :rtype: str
        """
        return self._product_code

    @product_code.setter
    def product_code(self, product_code):
        r"""Sets the product_code of this ExportImagesRequest.

        市场镜像的产品code。

        :param product_code: The product_code of this ExportImagesRequest.
        :type product_code: str
        """
        self._product_code = product_code

    @property
    def flavor_id(self):
        r"""Gets the flavor_id of this ExportImagesRequest.

        规格ID。

        :return: The flavor_id of this ExportImagesRequest.
        :rtype: str
        """
        return self._flavor_id

    @flavor_id.setter
    def flavor_id(self, flavor_id):
        r"""Sets the flavor_id of this ExportImagesRequest.

        规格ID。

        :param flavor_id: The flavor_id of this ExportImagesRequest.
        :type flavor_id: str
        """
        self._flavor_id = flavor_id

    @property
    def limit(self):
        r"""Gets the limit of this ExportImagesRequest.

        每页数量，范围0-100，默认100。

        :return: The limit of this ExportImagesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ExportImagesRequest.

        每页数量，范围0-100，默认100。

        :param limit: The limit of this ExportImagesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def offset(self):
        r"""Gets the offset of this ExportImagesRequest.

        偏移量,默认0。

        :return: The offset of this ExportImagesRequest.
        :rtype: int
        """
        return self._offset

    @offset.setter
    def offset(self, offset):
        r"""Sets the offset of this ExportImagesRequest.

        偏移量,默认0。

        :param offset: The offset of this ExportImagesRequest.
        :type offset: int
        """
        self._offset = offset

    @property
    def agent_version(self):
        r"""Gets the agent_version of this ExportImagesRequest.

        Agent版本，支持按照Agent版本筛选镜像。

        :return: The agent_version of this ExportImagesRequest.
        :rtype: str
        """
        return self._agent_version

    @agent_version.setter
    def agent_version(self, agent_version):
        r"""Sets the agent_version of this ExportImagesRequest.

        Agent版本，支持按照Agent版本筛选镜像。

        :param agent_version: The agent_version of this ExportImagesRequest.
        :type agent_version: str
        """
        self._agent_version = agent_version

    @property
    def sort_field(self):
        r"""Gets the sort_field of this ExportImagesRequest.

        用于排序，表示按照哪个字段排序。取值为镜像属性name、created_at字段，默认为name。

        :return: The sort_field of this ExportImagesRequest.
        :rtype: str
        """
        return self._sort_field

    @sort_field.setter
    def sort_field(self, sort_field):
        r"""Sets the sort_field of this ExportImagesRequest.

        用于排序，表示按照哪个字段排序。取值为镜像属性name、created_at字段，默认为name。

        :param sort_field: The sort_field of this ExportImagesRequest.
        :type sort_field: str
        """
        self._sort_field = sort_field

    @property
    def sort_type(self):
        r"""Gets the sort_type of this ExportImagesRequest.

        用于排序，表示升序还是降序，取值为asc和desc。与sort_field一起组合使用，默认为升序asc。

        :return: The sort_type of this ExportImagesRequest.
        :rtype: str
        """
        return self._sort_type

    @sort_type.setter
    def sort_type(self, sort_type):
        r"""Sets the sort_type of this ExportImagesRequest.

        用于排序，表示升序还是降序，取值为asc和desc。与sort_field一起组合使用，默认为升序asc。

        :param sort_type: The sort_type of this ExportImagesRequest.
        :type sort_type: str
        """
        self._sort_type = sort_type

    @property
    def language(self):
        r"""Gets the language of this ExportImagesRequest.

        语言类型。 * `zh-cn` - 中文 * `en-us` - 英文

        :return: The language of this ExportImagesRequest.
        :rtype: str
        """
        return self._language

    @language.setter
    def language(self, language):
        r"""Sets the language of this ExportImagesRequest.

        语言类型。 * `zh-cn` - 中文 * `en-us` - 英文

        :param language: The language of this ExportImagesRequest.
        :type language: str
        """
        self._language = language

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
        if not isinstance(other, ExportImagesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
